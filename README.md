# Ip-Snitch
A script (Currently aimed at devices using Termux) that periodically reports the IP to a connected Discord channel via a webhook (Every 30 seconds unless the ip is the same)
It sends the Local IP and the current user running the script (from whoami) to the connected server.

# How to use
1. Go to Discord and click on the edit channel setting on the server channel you wish to receive the message
2. Go to Integrations and click on Webhooks
3. Create a new Webhook and copy the webhook URL
4. Clone the repo to the desired device
5. Replace the Placeholder in .env.template with your url and rename the file to .env
6. Run the script
   

# Future features
Ip-Snitch may receive the following in the future if development continues
- Move from prototype to a main service
- Messaging the public IP (As an optional setting)
- Support for Windows machines
- Support for Commands

**Warning: Ip-Snitch is currently a late Prototype and may behave unexpectedly**

Ip-Snitch is licensed under the MIT License 