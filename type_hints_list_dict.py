# Get a list of tools, all as strings. No return


def display_agent_tools(tools: list[str]) -> None:
    for agent_tool in tools:
        print(agent_tool)


tools = ['Programmer', 'Code-analizer', 'Tester']

display_agent_tools(tools)









# # return a list with strings


# def get_available_tools() -> list[str]:
#     return ['Search', 'Calculator', 'FileReader']


# tools = get_available_tools()

# print(tools)









# # Return a Dictionary with the keys as strings and the values as strings


# def get_agent_config() -> dict[str, str]:
#     return {
#         'name': 'Researcher',
#         'model': 'GPT',
#         'status': 'Active'
#     }


# agent_config = get_agent_config()

# print(agent_config)
