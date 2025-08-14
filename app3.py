import streamlit as st

# 🏰 Student-to-House Dictionary
students = {
    "Hermione":"Gryffindor", "Harry":"Gryffindor", "Ron":"Gryffindor",
    "Draco":"Slytherin", "Hermione Granger":"Gryffindor", "Harry Potter":"Gryffindor",
    "Ron Weasley":"Gryffindor", "Draco Malfoy":"Slytherin", "Granger":"Gryffindor",
    "Potter":"Gryffindor", "Weasly":"Gryffindor", "Malfoy":"Slytherin",
    "Neville Longbottom":"Gryffindor", "Neville":"Gryffindor", "Longbottom":"Gryffindor",
    "Seamus Finnigan":"Gryffindor", "Seamus":"Gryffindor", "Finnigan":"Gryffindor",
    "Dean Thomas":"Gryffindor", "Dean":"Gryffindor", "Thomas":"Gryffindor",
    "Lavender Brown":"Gryffindor", "Lavender":"Gryffindor", "Brown":"Gryffindor",
    "Parvati Patil":"Gryffindor", "Parvati":"Gryffindor", "Fay Dunbar":"Gryffindor",
    "Fay":"Gryffindor", "Dunbar":"Gryffindor", "Vincent Crabbe":"Slytherin",
    "Vincent":"Slytherin", "Crabbe":"Slytherin", "Gregory Goyle":"Slytherin",
    "Gregory":"Slytherin", "Goyle":"Slytherin", "Blaise Zabini":"Slytherin",
    "Blaise":"Slytherin", "Zabini":"Slytherin", "Theodore Nott":"Slytherin",
    "Theodore":"Slytherin", "Nott":"Slytherin", "Millicent Bulstrode":"Slytherin",
    "Millicent":"Slytherin", "Bulstrode":"Slytherin", "Pansy Parkinson":"Slytherin",
    "Pansy":"Slytherin", "Parkinson":"Slytherin", "Daphne Greengrass":"Slytherin",
    "Daphne":"Slytherin", "Greengrass":"Slytherin", "Tracy Davis":"Slytherin",
    "Tracy":"Slytherin", "Davis":"Slytherin", "Justin":"Hufflepuff",
    "Wayne Hopkins":"Hufflepuff", "Wayne":"Hufflepuff", "Hopkins":"Hufflepuff",
    "Ernie Macmillan":"Hufflepuff", "Ernie":"Hufflepuff", "Macmillan":"Hufflepuff",
    "Zacharias Smith":"Hufflepuff", "Zacharias":"Hufflepuff", "Smith":"Hufflepuff",
    "Hannah Abbot":"Hufflepuff", "Hannah":"Hufflepuff", "Abbot":"Hufflepuff",
    "Susan Bones":"Hufflepuff", "Susan":"Hufflepuff", "Bones":"Hufflepuff",
    "Megan Jones":"Hufflepuff", "Megan":"Hufflepuff", "Jones":"Hufflepuff",
    "Leanne":"Hufflepuff", "Eleanor Branstone":"Hufflepuff", "Eleanor":"Hufflepuff",
    "Branstone":"Hufflepuff", "Laura Madley":"Hufflepuff", "Laura":"Hufflepuff",
    "Madley":"Hufflepuff", "Terry Boot":"Ravenclaw", "Terry":"Ravenclaw",
    "Boot":"Ravenclaw", "Michael":"Ravenclaw", "Corner":"Ravenclaw",
    "Michael Corner":"Ravenclaw", "Anthony Goldstein":"Ravenclaw", "Anthony":"Ravenclaw",
    "Goldstein":"Ravenclaw", "Mandy Brocklehurst":"Ravenclaw", "Mandy":"Ravenclaw",
    "Brocklehurst":"Ravenclaw", "Sue Li":"Ravenclaw", "Sue":"Ravenclaw", "Li":"Ravenclaw",
    "Isobel":"Ravenclaw", "Morag":"Ravenclaw", "MacDougal":"Ravenclaw",
    "Morag MacDougal":"Ravenclaw", "Isobel MacDougal":"Ravenclaw", "Macdougal":"Ravenclaw",
    "Morag Macdougal":"Ravenclaw", "Isobel Macdougal":"Ravenclaw", "Padma Patil":"Ravenclaw",
    "Padma":"Ravenclaw", "Lisa Turpin":"Ravenclaw", "Lisa":"Ravenclaw", "Turpin":"Ravenclaw",
    "Stephen Cornfoot":"Ravenclaw", "Stephen":"Ravenclaw", "Cornfoot":"Ravenclaw",
    "Kevin Entwhistle":"Ravenclaw", "Kevin":"Ravenclaw", "Entwhistle":"Ravenclaw"
}

# 🧙‍♂️ App UI
st.set_page_config(page_title="Hogwarts House Database")
st.title("Hogwarts House Database")
st.write("Enter a student's name from Hogwarts (1991–1998) to find their house.")

name = st.text_input("Student name").strip().title()

if st.button("Find House"):
    if name == "Patil":
        st.success("Parvati Patil is in Gryffindor and Padma Patil is in Ravenclaw.")
    elif name in students:
        st.success(f"{name} is in **{students[name]}**!")
    else:
        st.warning("Next time, please pick a student from Hogwarts in the years 1991–1998.")