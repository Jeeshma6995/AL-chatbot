from langchain.agents import create_agent
import json
def callingllm(m):
 agent = create_agent(
    model="google_genai:gemini-3.5-flash-lite",
    system_prompt="You are a AI chatbot",
 )

 result = agent.invoke(
    {"messages": [{"role": "user", "content": m}]}
 )
 f="data.json"
 with open(f, "r+") as file_obj:
    content = json.load(file_obj)

    dic = {
        "User": m,
        "chatbot": result["messages"][1].content[0]["text"]
    }
    content.append(dic)
    file_obj.seek(0)  
    json.dump(content, file_obj, indent=4)
    file_obj.truncate()
    return result["messages"][1].content[0]["text"]
