import os
import yaml
from colorama import Fore, Style, init
from nexus.core.engine import NexusEngine

init(autoreset=True)

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), 'config.yaml')
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            return yaml.safe_load(f)
    return {}

def main():
    config = load_config()
    engine = NexusEngine(config)
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}" + "="*60)
    print(f"{Fore.CYAN}{Style.BRIGHT}  ⚡ NEXUS — Privacy-First Local AI Voice & Task Assistant ⚡")
    print(f"{Fore.WHITE}  Created by {Fore.YELLOW}Ved Patel{Fore.WHITE} | Local Execution Mode")
    print(f"{Fore.CYAN}{Style.BRIGHT}" + "="*60)
    print(f"{Fore.LIGHTBLACK_EX}Commands: 'calc <expr>', 'note <text>', 'notes', 'sysinfo', 'help', 'exit'\n")

    while True:
        try:
            user_input = input(f"{Fore.GREEN}You > {Fore.WHITE}").strip()
            if not user_input:
                continue
            if user_input.lower() in ["exit", "quit", "bye"]:
                print(f"{Fore.CYAN}NEXUS > {Fore.WHITE}Goodbye Ved! Shutting down assistant.")
                break

            response = engine.process_command(user_input)
            print(f"{Fore.CYAN}NEXUS > {Fore.WHITE}{response}\n")

        except (KeyboardInterrupt, EOFError):
            print(f"\n{Fore.CYAN}NEXUS > {Fore.WHITE}Session terminated.")
            break

if __name__ == "__main__":
    main()
