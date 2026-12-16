def clean_my_list(some_list):
    '''
     Puhastab antud nimekirja elementide algusest ja lopust tuhikud ning reavahetused.
     
     Args:
     some_list (list): Nimekiri, mis sisaldab puhastamata tekstielemente (nt faili read koos /n margiga)

     Returns:
     list: Uus nimekiri, kus koik elemendid on puhastatud liigsetest tuhikutest ja reavahetustest.

    '''

    clean_list = []

    for element in some_list:
        clean_element = element.strip()
        clean_list.append(clean_element)

    return clean_list

    
