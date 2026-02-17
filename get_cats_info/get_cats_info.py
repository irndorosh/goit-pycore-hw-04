def get_cats_info(path):
    cats = []
    
    try:
        with open(path, 'r', encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue 

                parts = line.split(",")

                cats_data = {
                    "id": parts[0],
                    "name": parts[1],
                    "age": int(parts[2])
                }
                
                cats.append(cats_data)
            
        return cats
        
    except FileNotFoundError:
        print("File not found")
        return []

    except (IndexError, ValueError):
        print("File format is incorrect")
        return []
    
cats_info = get_cats_info("cats_file.txt")
print(cats_info)
