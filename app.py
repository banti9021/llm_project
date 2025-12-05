import streamlit as st

st.set_page_config(layout='wide')

st.title("AI")
st.subheader("AI Blog Campaign")

with st.sidebar:
    st.title("Input Your Blog Details")
    st.subheader("Enter details")

    blog_title = st.text_area("Keywords (comma-separated)")
    num_words = st.slider("Number of words", min_value=100, max_value=2000, step=250)
    num_image = st.number_input("Number of images", min_value=1, max_value=10, step=1)

    submit_button = st.button("Generate Blog")

if submit_button:
    st.success("Generating your blog...")

    # Demo: Show a sample image (you can replace this later)
    st.image("https://www.simplilearn.com/what-is-data-article")

    # Demo generated text (replace this with LLM output)
    st.write(f"### Blog Title: {blog_title}")
    st.write(f"**Words:** {num_words}")
    st.write(f"**Images:** {num_image}")
    st.write("Your AI-generated blog will appear here...")
