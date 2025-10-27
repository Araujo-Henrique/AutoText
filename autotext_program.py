import csv


def main():
    # This is for ask to user some keys and values to be changed.
    # Here we'll colect the inputs and print them later
    

    print("Welcome to autotext program. Please select an option: ")
    print()

    while True:
        try:
            print("1. Add new keyword")
            print("2. Delete a keyword")
            print("3. View keywords")
            print("4. Test keywords")
            print("5. Exit program")
            print()
            user_choice = int(input("Enter your choice: "))

            if user_choice == 1:

                keyword = input("Please add a keyword: ")
                mean = input(f"Please add the mean for {keyword}: ")
                add_auto_text(keyword, mean)
                print(f"The keyword {keyword} has been added")

            elif user_choice == 2:
                keyword = input("Witch value do you want to remove? ")
                delete_auto_text(keyword)

            elif user_choice == 3:
                print(f"This is your keywords and means: {auto_text_dict}")

            elif user_choice == 4:
                    text = input("Please add a text using the keyword to be tested: ")
                    text_sub = sub_auto_text(text)
                    print("This is the text after autotext:", text_sub)
                    print(f"{auto_text_dict}")

            elif user_choice == 5:
                print("Thaks for use our program! See you later.")
                break




        except ValueError:
            print("Sorry! This value is invalid.")
            print()





auto_text_dict = {}
def add_auto_text(keyword, mean):
    # The function will recieve the values and add in a dictionary called "auto_text_dict"
    auto_text_dict[keyword] = mean

    with open("autotext.csv", "a", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow([keyword, mean])

def delete_auto_text(keyword):
    if keyword in auto_text_dict:
        auto_text_dict.pop(keyword)
        print(f"The keyword {keyword} has been deleted")
        with open("autotext.csv", "w", newline="") as csv_file:
            writer = csv.writer(csv_file)
            for key, value in auto_text_dict.items():
                writer.writerow([key, value])
    else:
        print(f"The keyword {keyword} doesn't exist")
    

def sub_auto_text(text):
    # The magic trick happens here. The program will read the key and than change it 
    words = text.split()
    for i in range(len(words)):
        if words[i] in auto_text_dict:
            words[i] = auto_text_dict[words[i]]
    return " ".join(words)

# Call main to start this program.
if __name__ == "__main__":
    main()