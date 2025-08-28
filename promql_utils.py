def convert_to_promql(prompt: str) -> str:
    prompt = prompt.lower()
    if "cpu" in prompt:
        return "rate(node_cpu_seconds_total[1m])"
    elif "memory" in prompt:
        return "node_memory_Active_bytes"
    elif "disk" in prompt:
        return "node_disk_io_time_seconds_total"
    else:
        return "up"