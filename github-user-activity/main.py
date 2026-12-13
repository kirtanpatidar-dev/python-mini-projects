import sys
import requests


def github_user_activity(username):
    url = f"https://api.github.com/users/{username}/events"

    responce = requests.get(url)
    if responce.status_code == 200:
        events = responce.json()

        if not events: 
            print(f"No recent activity found for the {username} for the last 30 days.")
            sys.exit(1)

        print(f"        ****Latest events by {username} ******.\n\n\n")

        for event in events:
            print_event(username, event)
    elif responce.status_code == 404:
        print(f"Username with {username} not found.")
    else:
        print(f"Error fetching events for {username}: {responce.status_code}")


def print_event(username, event):
    if event["type"] == "PushEvent":
        print(f"Pushed a commit to {event['repo']['name']}.")
    elif event["type"] == "CreateEvent":
        branch =  event['payload']['ref'] or event['repo']['name']
        print(f"Created {event['payload']['ref_type']} {branch}.")
    elif event["type"] == "DeleteEvent":
        print(f"Deleted {event['payload']['ref_type']} {event['payload']['ref']}.")
    elif event["type"] == "ForkEvent":
        print(f"Forked {event['repo']['name']}.")
    elif event["type"] == "PublicEvent":
        print(f"Changed the visibility to public for {event['repo']['name']}.")
    elif event["type"] == "CommitCommentEvent":
        print(f"Commit comment created on {event['repo']['name']}.")
    elif event["type"] == "IssuesEvent":
        print(f"Issue {event['payload']['action']} on {event['repo']['name']}.")
    elif event["type"] == "IssueCommentEvent":
        print(f"Commented on issue on {event['repo']['name']}.")
    elif event["type"] == "PullRequestEvent":
        print(f"Pull request {event['payload']['action']} on {event['repo']['name']}")
    elif event["type"] == "PullRequestReviewEvent":
        print(f"Pull request review {event['payload']['action']} on {event['repo']['name']}")
    elif event["type"] == "WatchEvent":
        print(f"Starred {event['repo']['name']}")
    elif event["type"] == "MemberEvent":
        print(f"{username} accepted an invitaion to join {event['repo']['name']}")
    elif event["type"] == "DiscussionEvent":
        print(f"Discussion created on {event['repo']['name']}")
    else:
        print(event["type"])


if __name__=="__main__":
    if len(sys.argv) == 2:
        github_user_activity(sys.argv[1])
    elif len(sys.argv) < 2:
        print("You need to provide an username as command line argument.")
    elif len(sys.argv) > 2: 
        print("This program only accept one command line argument.")
    else:
        print("Something went wrong.")
