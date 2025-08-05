import paramiko
import time

# IP address of devices
devices = {
    "R0": "172.31.191.1",
    "S0": "172.31.191.2",
    "S1": "172.31.191.3",
    "R1": "172.31.191.4",
    "R2": "172.31.191.5",
}

# username and private key path
username = "admin"
key_path = "/home/devasc/.ssh/id_rsa"

private_key = paramiko.RSAKey.from_private_key_file(key_path)

# Connect to devices
for name, ip in devices.items():
    print(f"Connecting to {name} ({ip})...")
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        client.connect(hostname=ip, username=username, pkey=private_key, look_for_keys=False)
        print(f"Connected to {name}")

        # Run commands
        commands = ["show run"]
        for command in commands:
            print(f"Executing: {command}")
            stdin, stdout, stderr = client.exec_command(command)
            output = stdout.read().decode().strip()
            print(f"{name} output:\n{output}\n")

            if name == "R0":
                with open("R0-running-config.txt", "w") as  file:
                    file.write(output)
                print("Saved R0-running-config to R0-running-config.txt")

        time.sleep(1)
        client.close()
        print(f"Disconnected from {name}\n")
    
    except Exception as e:
        print(f"Failed to connect to {name}: {e}")