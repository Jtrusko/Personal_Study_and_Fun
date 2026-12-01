def print_heart_with_name():
    name = input("Enter your name: ")
    name_length = len(name)
    max_width = 40

    # Ensure the name fits within the heart
    if name_length > max_width - 4:
        print("Name too long to fit in the heart. Please use a shorter name.")
        return

    # Create the heart shape using ASCII art
    heart_art = [
        "        *****     *****        ",
        "     ********** **********     ",
        "   ***********************    ",
        "  *************************   ",
        " ***************************  ",
        " ***************************  ",
        "  *************************   ",
        "   ***********************    ",
        "    *********************     ",
        "      *****************       ",
        "        *************         ",
        "           *******            ",
        "              *               "
    ]

    # Center the name and place it in the middle of the heart
    center_row = 6
    heart_with_name = []

    for i, line in enumerate(heart_art):
        if i == center_row:
            # Insert the name at the center, padded to fit within the heart
            padding = (len(line) - name_length) // 2
            line = line[:padding] + name + line[padding + name_length:]
        heart_with_name.append(line)

    # Print the heart with the name
    print("\n".join(heart_with_name))


print_heart_with_name()
