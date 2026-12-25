"""Small local knowledge base with transparent keyword retrieval."""
ARTICLES = [
    {"title":"DNS troubleshooting","keywords":["dns","website","domain","resolve","websites"],
     "steps":["Check whether other devices can open the same website.","Confirm the device has a valid network connection.","Review the configured DNS resolver.","If authorized, ask an administrator before changing DNS settings."]},
    {"title":"Wi-Fi troubleshooting","keywords":["wifi","wi-fi","wireless","connected","internet"],
     "steps":["Confirm airplane mode is off.","Check whether the device is connected to the intended network.","Compare connectivity with another trusted device.","If the issue persists, collect the error and contact IT."]},
    {"title":"IP connectivity","keywords":["ip","network","gateway","ping","connection"],
     "steps":["Confirm the device has an IP address.","Check whether the default gateway is present.","Test access to an approved internal resource.","Escalate repeated packet loss to the network team."]},
    {"title":"Low disk space","keywords":["disk","storage","space","full","drive"],
     "steps":["Review available storage using the operating system settings.","Identify large user files without deleting anything.","Back up important data before cleanup.","Request approval before removing managed files or applications."]},
    {"title":"Account access","keywords":["password","login","account","locked","authentication"],
     "steps":["Verify the username and sign-in portal.","Check for an account-lockout message.","Use the organization's approved password-reset process.","Never share passwords or one-time codes with the assistant."]},
]

def retrieve(query: str):
    words=set(query.lower().replace("-"," ").split())
    ranked=[]
    for article in ARTICLES:
        score=sum(1 for key in article["keywords"] if key in words or key in query.lower())
        if score:
            ranked.append((score,article))
    ranked.sort(key=lambda item:item[0], reverse=True)
    return [article for _,article in ranked[:2]]
