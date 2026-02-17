def total_salary(path):
    total = 0
    count = 0
    
    try:
        with open(path, 'r', encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                
                parts = line.split(",")
                total += int(parts[1])
                count += 1
            
        if count > 0:
            average = total / count
        else:
            average = 0
            
        return total, average
        
    except FileNotFoundError:
        print("File not found")
        return 0, 0

    except (IndexError, ValueError):
        print("File format is incorrect")
        return 0, 0
    
total, average = total_salary("total_salary.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
