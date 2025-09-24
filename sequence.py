# app_decimal_sequence.py
import itertools
import streamlit as st

def generate_decimal_sequence(limit):
    """
    Generate the decimal number system step by step.
    """
    count = 0

    # First yield the base set (0..9)
    for d in range(10):
        yield d
        count += 1
        if count >= limit:
            return

    length = 2  # start with 2-digit numbers
    while count < limit:
        for first in range(1, 10):  # first digit 1–9
            for tail in itertools.product(range(10), repeat=length - 1):
                digits = (first,) + tail
                num = 0
                for d in digits:
                    num = num * 10 + d
                yield num
                count += 1
                if count >= limit:
                    return
        length += 1


# --- Streamlit app ---
st.title("Decimal Sequence Generator 🔢")
st.write("Generate the decimal number system in order.")

limit = st.number_input("Enter how many numbers to generate:", min_value=1, value=20, step=1)

if st.button("Generate"):
    st.write(f"### First {limit} numbers:")
    gen = generate_decimal_sequence(limit)
    st.write(", ".join(str(num) for num in gen))
