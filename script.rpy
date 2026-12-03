define config.console = True


define p = Character("Professor", color="#F5D49B")
define s = Character("Student", color="#A7D8FF")
define f = Character("Classmate", color="#B6F0BD")
define w = Character("Worker", color="#FFD0B0")
define b = Character("Bookseller", color="#E7C1FF")

image bga = im.Scale("images/classroom.png", 1920, 1080)
image bgb = im.Scale("images/victorian_street.png", 1920, 1080)
image bgc = im.Scale("images/bookshop.png", 1920, 1080)

image student = "images/student.png"
image professor = "images/professor.png"
image worker = "images/worker.png"
image bookseller = "images/bookseller.png"

transform left_character:
    xalign 0.12
    yalign 1.0
    zoom 0.48

transform right_character:
    xalign 0.88
    yalign 1.0
    zoom 0.48

# A variable remembers what the student learned.
default lesson = ""

label start:
    $ lesson = ""

    play music "audio/bg.mp3" fadein 2.0 volume 0.25

    scene black with fade


    # SCENE 1: CLASSROOM
    scene bga with fade
    show professor at right_character with dissolve
    show student at left_character with dissolve

    "A literature class is in progress at a modern university."
    p "Today we are discussing the Victorian Age. How did changes in society affect literature?"
    s "We keep reading about factories, poverty, and class. I wonder what those streets actually looked like."
    p "Try to imagine the world these writers were observing."
    "The professor's voice gradually seems far away."
    s "Why does everything suddenly feel so strange?"

    # SCENE 2: TIME TRAVEL
    scene black with fade
    "You hear footsteps and a horse-drawn carriage passing nearby."
    scene bgb with fade
    show student at left_character with dissolve

    s "Where am I? This cannot be my university!"
    "You discover that you are in London in the year 1851."
    s "Have I travelled into the Victorian Age?"

    menu:
        "Where should the student explore first?"
        "Follow the workers along the street":
            jump worker_scene
        "Enter the small bookshop":
            jump bookshop_scene

label worker_scene:
    scene bgb with fade
    show student at left_character with dissolve
    show worker at right_character with dissolve

    "The student walks along a busy street and meets a worker."
    s "Excuse me. Has the growth of industry changed people's lives?"
    w "There may be more work, but not everyone shares equally in the benefits. Life can be difficult for working families."
    s "So progress and inequality can exist together?"
    w "Yes. You should ask whose lives are improving and whose are not."

    $ lesson = "Industrial progress could coexist with poverty and inequality."
    jump classroom_return

label bookshop_scene:
    scene bgc with fade
    show student at left_character with dissolve
    show bookseller at right_character with dissolve

    "The student enters a small bookshop filled with books."
    s "Do novels only tell entertaining stories?"
    b "Not always. Some authors also write about poverty, family life, and the problems of society."
    s "So a novel can help readers question the world they live in?"
    b "Yes. You might read Mary Barton by Elizabeth Gaskell, published in 1848."

    $ lesson = "Victorian novels could explore social problems as well as tell stories."
    jump classroom_return

label classroom_return:
    # SCENE 4: RETURN TO CLASS
    scene black with fade
    "The Victorian street begins to disappear. You hear a familiar voice."

    scene bga with fade
    show student at left_character with dissolve
    f "Hey! Wake up! The professor is asking you a question!"
    s "Wait... I'm back in the classroom?"

    show professor at right_character with dissolve
    p "Can you explain one way Victorian social conditions influenced literature?"
    s "I think I can. [lesson]"
    "The student realises that exploring the imagined past has helped connect literature with social history."

    stop music fadeout 2.0
    scene black with fade
   
