def read_ips(filename):
    with open(filename, 'r') as file:
        return set(line.strip() for line in file if line.strip())

def write_ips(filename, ip_list):
    with open(filename, 'w') as file:
        for ip in sorted(ip_list):
            file.write(ip + '\n')

def compare_ip_files(file1, file2):
    ips1 = read_ips(file1)
    ips2 = read_ips(file2)

    duplicates = ips1 & ips2            # Common IPs
    unique_ips = ips1 ^ ips2            # IPs in either file1 or file2, but not both

    write_ips("duplicate_ips.txt", duplicates)
    write_ips("unique_ips.txt", unique_ips)

    print("✅ Comparison complete.")
    print(f"🟩 Duplicates saved to 'duplicate_ips.txt' ({len(duplicates)} IPs)")
    print(f"🟦 Unique IPs saved to 'unique_ips.txt' ({len(unique_ips)} IPs)")

if __name__ == "__main__":
    compare_ip_files("ips1.txt", "ips2.txt")