import streamlit as st
from utils import client, run_sqlite_query, tools


st.set_page_config(page_title="Chat Page", layout="wide")



st.title("Receipt Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What is my total expense?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=1024,
            tools=tools,
            messages=st.session_state.messages
        )

        if response.stop_reason == "tool_use":
            tool_use = response.content[-1] 
            query = tool_use.input["query"]
            
            with st.status(f"Searching database...", expanded=False):
                st.code(query, language="sql")
                results = run_sqlite_query(query)
                st.write(results)

            final_response = client.messages.create(
                model="claude-haiku-4-5",
                max_tokens=1024,
                tools=tools,
                messages=[
                    *st.session_state.messages,
                    {"role": "assistant", "content": response.content},
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "tool_result",
                                "tool_use_id": tool_use.id,
                                "content": str(results),
                            }
                        ],
                    },
                ],
            )
            answer = final_response.content[0].text
        else:
            answer = response.content[0].text

        st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})