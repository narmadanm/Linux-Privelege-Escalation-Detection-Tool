import subprocess


def run_command(command):
    try:
        result = subprocess.check_output(command, shell=True, stderr=subprocess.DEVNULL)
        return result.decode().strip()
    except:
        return None