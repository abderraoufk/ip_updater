import sys
import re

def update_config(file_path, er1_ip, er2_ip, output_path=None):
    with open(file_path, 'r') as f:
        lines = f.readlines()

    updated_lines = []
    for line in lines:
        stripped = line.strip()

        if stripped.startswith("crypto isakmp key Cisco address"):
            updated_lines.append(f"crypto isakmp key Cisco address {er2_ip}\n")

        elif stripped.startswith("set peer"):
            updated_lines.append(f" set peer {er2_ip}\n")

        elif stripped.startswith("tunnel destination"):
            updated_lines.append(f" tunnel destination {er2_ip}\n")

        elif stripped.startswith("permit gre host"):
            updated_lines.append(f" permit gre host {er1_ip} host {er2_ip}\n")

        else:
            updated_lines.append(line)  # Keep original

    out_path = output_path if output_path else file_path
    with open(out_path, 'w') as f:
        f.writelines(updated_lines)

    print(f"Config updated successfully in {out_path}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python update_config.py <config_file> <ER1_new_IP> <ER2_new_IP> [output_file]")
        sys.exit(1)

    config_file = sys.argv[1]
    er1_new_ip = sys.argv[2]
    er2_new_ip = sys.argv[3]
    output_file = sys.argv[4] if len(sys.argv) > 4 else None

    update_config(config_file, er1_new_ip, er2_new_ip, output_file)
