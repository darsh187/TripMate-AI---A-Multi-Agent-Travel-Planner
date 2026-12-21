from tools.tavily_pool import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent

# res = tavily_search("Best hotels in India")
# res =  print(search_flights("Plan a 7 days Japan trip from Delhi"))

user_input = input("Enter travel request: ")
response = run_travel_agent(
    user_point=user_input,
    thread_id="test_user"
)
print("\n FINAL RESPONSE:\n")
print(response["answer"])