
#asks the user if they want to get a drawing tutorial or a writing prompt, decides whole programe
w_d = input("do you want to write or draw? w/d ").strip().lower()

#if the user said drawing tutorial
if w_d == "d":
    from PIL import Image
    
#asks the user what they want to draw
    user_input = input("What do you want to draw today? Just one keyword please! :) ").strip().lower()

#searches the dataset called drawing_tut_dataset for the user input and trys to match it with a tutorial
    #searches user input against the dataset
    def search_file(drawing_tut_dataset, user_input):
        matches = []
        #opens the dataset so that it can read the file
        with open(drawing_tut_dataset, "r") as file:
          for line in file:
            if ": " in line:
              #understands that if there is a colon, then space, that is the word the keyword is linked to
              first_word, rest = line.split(": ", 1)
              #understands that from a comma space to a comma, that is one keyword
              words = [w.strip() for w in rest.split(", ")]
              if user_input in words:
                  #checks if the user input matches any of the keywords in the text file
                  matches.append(first_word.strip())
        return matches
    #creates the variable called results which searches the file for the user input
    results = search_file("drawing_tut_dataset.txt", user_input)

#prints the tutorial is it was found
    if results:
        #prints the matches that it found i.e user input = human, response = eye, nose, mouth, ear, hair, head, female anatomy, male anatomy
        print(", ".join(results))
        for item in results:
            #looks for a file called '[response].jpg'
            filename = f"{item}.jpg"
            try:
                #opens the file that it just searched for
                img = Image.open(filename)
                #shows the file that it just searched for to the user
                img.show()
            #if it could not find the file, it will display this message with the file name it could not find at the end
            except FileNotFoundError:
                print(f"Could not find image {filename}")

#if it cant find a match in the dataset, it will display this message
    else:
        print("No matches! Sorry! Maybe try with another key word?")

#if the user chose to get writing prompts
if w_d == "w":
#asks what the user wants to write
    user_input = input("What do you want to write today? Just one keyword please! :) ").strip().lower()

#searches the dataset called writing_promt_dataset for the keyword the user input - all of this works the same way as the drawing code
    def search_file(writing_prompt_dataset, user_input):
        matches_w = []
        with open(writing_prompt_dataset, "r") as file:
          for line in file:
            if ": " in line:
              first_word, rest = line.split(": ", 1)
              words_w = [w.strip() for w in rest.split(", ")]
              if user_input in words_w:
                  matches_w.append(first_word.strip())
        return matches_w
    results_w = search_file("writing_prompt_dataset.txt", user_input)

#if the user input is matched with a keyword it responds with some writing prompts- all works the same way as the drawing code
    if results_w:
        print(", ".join(results_w))
        for item in results_w:
            filename = f"{item}.txt"
            try:
                with open(filename, "r") as f:
                    content = f.read()
                    print(content)
            except FileNotFoundError:
                print(f"Could not find prompt {filename}")
            
#if it does not find a match it displays this message   
    else:
        print("No matches! Sorry! Maybe try with another key word?")