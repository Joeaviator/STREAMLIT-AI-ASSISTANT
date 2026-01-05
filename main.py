import config 
import streamlit as st
from google import genai
from google.genai import types
#Inititalize API KEY
client=genai.Client(api_key=config.API_KEY)
#Function to generate response from gemini
def generate_response(prompt):
    try:
        response=client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Aww snap: {str(e)}"
#Setup streamlit
st.set_page_config(page_title="StarVortexAI", page_icon="🌠")
st.title("StarVortexAI: Your Ultimate OTG bot🏃")
st.write("Ask m anything.... Not to brag but I know a lot! ")
#Session State for Chat history
if 'messages' not in st.session_state:
    st.session_state.messages= [] # Sessions state initializing
#Display chat messages from history
for message in st.session_state.messages:
    if message['role']=="user":
        st.chat_message("user",avatar="👤").write(message['content'])
    else:
        st.chat_message("assistant", avatar="✨").write(message['content'])
user_input=st.chat_input("Type your 'curiosity' here........ ")
if user_input:
    st.session_state.messages.append({
        "role":"user",
        "content":user_input
    })
    with st.spinner("🤔......"):#(":robot_face:Thinking....")
        response=generate_response(user_input)
    st.session_state.messages.append({
        "role":"assistant",
        "content":response
    })
    st.chat_message("user", avatar="👤").write(user_input)
    st.chat_message("assistant", avatar="✨").write(response)
#footer
st.markdown("""
<style>
            .footer{
            position:fixed;
            bottom:0;
            left:0;
            width:100%;
            color:cyan;
            text-align:center;
            padding:10px;
            font-size:16px;
            }</style>
            """,unsafe_allow_html=True)
st.markdown('<div class="footer"Developed by IncognitoHacker573</div>',unsafe_allow_html=True)

