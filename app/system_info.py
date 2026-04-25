import os

def run_command(command):
    try:
        result = os.popen(command).read().strip()
        return result
    except Exception as e:
        return None

def get_system_data():
    cpu = run_command("top -bn1 | grep 'Cpu(s)' | awk '{print $2 + $4}'")
    memory = run_command("free | awk 'NR==2{printf \"%.2f\", $3*100/$2 }'")
    disk = run_command("df / | awk 'NR==2 {print $5}' | tr -d '%'")

    return {
        "cpu_usage_percent": float(cpu) if cpu else None,
        "memory_usage_percent": float(memory) if memory else None,
        "disk_usage_percent": int(disk) if disk else None
    }
