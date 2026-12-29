
import streamlit as st
import random
import string

# Page settings
st.set_page_config(
    page_title="Password Generator",
    page_icon="🔐"
)

# Title
st.title("🔐 Password Generator")
st.write("Generate your own strong random password!")

# Get password length
length = st.number_input(
    "Enter password length:",
    min_value=4,
    max_value=64,
    value=12
)

# Generate password button
if st.button("Generate Password"):

    # Character categories
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    numbers = string.digits
    symbols = string.punctuation

    # Include at least one character from each category
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(numbers),
        random.choice(symbols)
    ]

    # Combine all characters
    all_characters = uppercase + lowercase + numbers + symbols

    # Generate remaining characters
    for i in range(int(length) - 4):
        password.append(random.choice(all_characters))

    # Shuffle password
    random.shuffle(password)

    # Convert list into string
    final_password = "".join(password)

    # Display password
    st.success("Password Generated Successfully!")
    st.code(final_password)

    st.info("Click Generate Password again for a new password.")

