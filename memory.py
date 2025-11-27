# memory.py
# Short-term memory system for last 10 interactions

memory_list = []

def add_to_memory(role, message):
    """
    Adds a message to memory.
    role: "user" or "agent"
    """
    memory_list.append({"role": role, "message": message})
    # Keep only last 10 messages
    if len(memory_list) > 10:
        memory_list.pop(0)

def get_memory():
    """
    Returns the memory list.
    """
    return memory_list
