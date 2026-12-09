import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
# asdasd
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 1important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}

            /* VOXNEXA - Fix text visibility */
            .stApp,
            .stApp p,
            .stApp h1,
            .stApp h2,
            .stApp h3,
            .stApp h4,
            .stApp label,
            .stApp li,
            .stApp [data-testid="stMarkdownContainer"],
            .stApp [data-testid="stMarkdownContainer"] * {
            color: #1F2937 !important;
                                         }

            /* Input text */
            .stApp input,
            .stApp textarea,
            .stApp select {
            color: #1F2937 !important;
                                          }

            /* Button text */
            .stApp button,
            .stApp button * {
            color: #FFFFFF !important;
                                 } 

            /* Fix input field visibility */
            .stApp input,
            .stApp textarea,
            .stApp [data-baseweb="input"] input,
            .stApp [data-baseweb="base-input"] input {
            background-color: #FFFFFF !important;
            color: #1F2937 !important;
            -webkit-text-fill-color: #1F2937 !important;
            caret-color: #2563EB !important;
            opacity: 1 !important;
                                }

            /* Placeholder visibility */
            .stApp input::placeholder,
            .stApp textarea::placeholder {
            color: #6B7280 !important;
            -webkit-text-fill-color: #6B7280 !important;
            opacity: 1 !important;
                   }

            /* Input border */
            .stApp [data-baseweb="input"],
            .stApp [data-baseweb="base-input"] {
            background-color: #FFFFFF !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 8px !important;
                                         }                        
        </style>  

                """
            ,unsafe_allow_html=True)