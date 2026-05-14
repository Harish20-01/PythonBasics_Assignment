import paramiko

hostname = "test.rebex.net"
username = "demo"
password = "password"
port = 22

try:
    ssh = paramiko.SSHClient()

    ssh.set_missing_host_key_policy(
        paramiko.AutoAddPolicy()
    )

    print("Connecting...")

    ssh.connect(
        hostname=hostname,
        username=username,
        password=password,
        port=port
    )

    print("Connected Successfully")

    stdin, stdout, stderr = ssh.exec_command("ls")

    print("OUTPUT :\n")
    print(stdout.read().decode())

    ssh.close()

except Exception as e:
    print("Error:", e)