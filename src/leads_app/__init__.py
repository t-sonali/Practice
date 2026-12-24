#import requests
#from rich import print




#def main() -> None:
    #lead_name = "Asha"
    #print(f"[bold green]Hello from {lead_name}![/bold green]")
    #print(f"[bold blue]request version: {requests.__version__}[/bold blue]")

import os
from dotenv import load_dotenv
load_dotenv()

def main() -> None:
    api_key = os.getenv("LLM_API_KEY")
    if not api_key:
        raise RuntimeError("LLM_API_KEY is missing. Add it to your .env file.")
    print(f"Key loaded, ends with: ...{api_key[-4:]}")
    print(os.getenv("APP_ENV", "production"))