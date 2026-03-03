from instagrapi import Client

cl = Client()
cl.login("pgnr_bot", "PGNR_KRISHRANA")  # use your bot account

# Get your recent threads (increase amount if group is old/not in first 30)
threads = cl.direct_threads(amount=50)  # or 100 if needed

print("\n=== Your Instagram DM Threads (Groups & 1-on-1) ===\n")
for thread in threads:
    thread_id = thread.id          # This is the big number you want!
    users = thread.users or []     # List of people in the chat
    usernames = [u.username for u in users if u] if users else ["Unknown/Empty"]
    
    # Show if it's a group (more than 2 users including you)
    is_group = len(users) > 2
    title = thread.title if hasattr(thread, 'title') and thread.title else ""
    
    print(f"Thread ID: {thread_id}")
    print(f"Participants ({len(users)}): {', '.join(usernames)}")
    if title:
        print(f"Group Name/Title: {title}")
    print(f"Is Group? {'YES 🔥' if is_group else 'No (1-on-1)'}")
    print(f"Last Activity: {thread.last_activity_at if hasattr(thread, 'last_activity_at') else 'N/A'}")
    print("-" * 60)