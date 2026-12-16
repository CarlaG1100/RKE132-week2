def sort_data_alph(file_path):
    
    data_from_file = []

    with open(file_path, "r", encoding="utf-8") as f:

        for line in f:
            data_from_file.append(line.strip())

    data_from_file.sort()

    


    
        
sort_data_alph(r"data\todo.txt")


