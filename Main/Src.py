import sys
try:
    import requests,subprocess,dotenv,os,schedule,time
except ImportError as e:
    print(f"Missing module: {e.name}. Please install it using pip.")
    sys.exit(1)

dotenv.load_dotenv()

WebhookURL = os.getenv("Webhook")
if not WebhookURL:
    print("Im not gonna Sugarcoat it... \nWebhook URL not found in environment variables.")
    sys.exit(1)

LastIP = None
FailCount = 0 # Redundant till I add handelling in the future

def FetchIP():
    global LastIP
    IpFetch = subprocess.run(
        ["ifconfig"],
        capture_output=True,
        text=True
    )

    if IpFetch.returncode != 0:
        return False

    for Line in IpFetch.stdout.splitlines():
        if "inet " in Line:
            IP = Line.split()[1]
            if not IP.startswith("127.") and IP != LastIP:
                LastIP = IP
                return IP

    return None

    
                

def GetUsername():
    NameFetch = subprocess.run(
        ["whoami"],
        capture_output=True,
        text=True
    )

    if NameFetch.returncode == 0:
        Username = NameFetch.stdout.strip()
        
    else:
        Username = "Unknown"

    return Username



def SendMessage(IP,Username):
    Response = requests.post(
        WebhookURL,
        json = {
            "content": f"🟢 Server online!\n🛜 IP: `{IP}`\n👤 Username: `{Username}`"
        },
        timeout= 15
    )
    Response.raise_for_status()



def Main():
    IP = FetchIP()
    global FailCount
    if IP:
        Username = GetUsername()
        SendMessage(IP,Username)
        FailCount = 0
    elif IP is None:
        FailCount += 1
        print("Failed to fetch IP address.")
    
        

    




schedule.every(30).seconds.do(Main)


while True:
    schedule.run_pending()
    time.sleep(1)