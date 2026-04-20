import ollama
from ollama import chat, ChatResponse
import gradio as gr
import requests

MODEL = 'qwen3'
API_KEY = 'key'# replace with your api key

def get_weather(city):
    """
    Retrieves real-time weather metrics for a specified location using the WeatherAPI.
    Args:
        city (str): The name of the city (e.g., 'Alexandria').
    """
    # Note: Added a small check to ensure city is passed correctly
    res = requests.get('http://api.weatherapi.com/v1/current.json', 
                       params={'key':API_KEY,'q': city})
    data = res.json()
    print(data)
    if 'current' in data:
        return str(data['current'])
    return "Error: Could not retrieve weather data."

def tool(response,messages,**kwargs):
    print('using weather tool')
                # Execute the tool locally
    tool_result = get_weather(**kwargs)
    updated_messages = messages + [
            response.message,
            {"role": "tool", "content": tool_result}
        ]                                     
    # 3. Send the result back to the model for the final answer
    final_response = chat(
        model=MODEL,
        messages=updated_messages
    )
    if final_response.message.tool_calls:
        for call in final_response.message.tool_calls:
            if call.function.name == 'get_weather':
                return tool(final_response,updated_messages,**call.function.arguments)

    return final_response.message.content



def AI(message: str, history: list):

    formatted_history = [{"role":"system","content":"""you are a smart weather app called Weetho
                           you help people choose what to wear based on weather data you fetch 
                          be nice and polite answer only questions related to weather """}]
    for msg in history:
        content = msg['content']

        if isinstance(content, list):
            content = " ".join([part['text'] for part in content if 'text' in part])        # 
      
        formatted_history.append({
            "role": msg['role'],
            "content": content
        })

    messages = formatted_history + [{"role": "user", "content": message}]

    print('running model... ')

    response: ChatResponse = chat(
        model=MODEL,
        messages=messages,
        tools=[get_weather],
        options={'think':False}
    )
    
    if response.message.tool_calls:
        for call in response.message.tool_calls:
            if call.function.name == 'get_weather':
                return tool(response,messages,**call.function.arguments)

    return response.message.content or ""

demo = gr.ChatInterface(
    fn=AI,
    examples=["Hello", "What is the weather in Khartoum?"],
    title="Weetho",
)
if __name__ == "__main__":
    demo.launch(debug=True)