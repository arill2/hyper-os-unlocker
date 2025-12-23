import subprocess
import sys
import os
import platform
import time
import random
import hashlib
import json
import linecache
from datetime import datetime, timezone, timedelta
import statistics

# Instalasi dependensi
def install_package(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

daftar_paket = ["requests", "ntplib", "pytz", "urllib3", "icmplib", "colorama", "rich"]
for package in daftar_paket:
    try:
        __import__(package)
    except ImportError:
        print(f"Memasang paket {package}...")
        install_package(package)

os.system('cls' if os.name == 'nt' else 'clear')

import ntplib
import pytz
import urllib3
from icmplib import ping
from colorama import init, Fore, Style

# Rich Imports
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.layout import Layout
from rich.live import Live
from rich.table import Table
from rich.align import Align
from rich.text import Text
from rich.style import Style as RichStyle
from rich.box import DOUBLE, ROUNDED

# Konfigurasi Rich
console = Console()

# Konfigurasi warna legacy (untuk kompatibilitas jika ada sisa)
init(autoreset=True)
col_g = Fore.GREEN 
col_gb = Style.BRIGHT + Fore.GREEN 
col_b = Fore.BLUE 
col_bb = Style.BRIGHT + Fore.BLUE 
col_y = Fore.YELLOW 
col_yb = Style.BRIGHT + Fore.YELLOW 
col_r = Fore.RED 
col_rb = Style.BRIGHT + Fore.RED 

# Daftar server NTP
ntp_servers = [
    "ntp0.ntp-servers.net", "ntp1.ntp-servers.net", "ntp2.ntp-servers.net",
    "ntp3.ntp-servers.net", "ntp4.ntp-servers.net", "ntp5.ntp-servers.net",
    "ntp6.ntp-servers.net"
]

MI_SERVERS = ['161.117.96.161', '20.157.18.26']

def create_header():
    """Membuat header premium"""
    grid = Table.grid(expand=True)
    grid.add_column(justify="center", ratio=1)
    grid.add_column(justify="right")
    
    title = Text("HYPEROS BOOTLOADER UNLOCK TOOL", style="bold cyan")
    subtitle = Text("Premium Enterprise Edition", style="italic magenta")
    
    header_panel = Panel(
        Align.center(
            Text.assemble(title, "\n", subtitle),
            vertical="middle",
        ),
        box=DOUBLE,
        border_style="bright_blue",
        padding=(1, 2),
        title="[bold green]v070425[/bold green]",
        subtitle="[bold red]Authorized Access Only[/bold red]"
    )
    return header_panel

def animasi_startup(version="ARU_FHL_v070425"):
    """Animasi startup premium dengan Rich"""
    console.clear()
    
    # Tampilkan Header
    console.print(create_header())
    
    # System Check Simulation
    with Progress(
        SpinnerColumn(spinner_name="dots"),
        TextColumn("[bold blue]{task.description}"),
        BarColumn(bar_width=None, style="blue", complete_style="green"),
        TaskProgressColumn(),
        console=console
    ) as progress:
        task1 = progress.add_task("[cyan]Initializing System Components...", total=100)
        task2 = progress.add_task("[magenta]Loading Security Protocols...", total=100, start=False)
        task3 = progress.add_task("[yellow]Connecting to Mi Servers...", total=100, start=False)
        
        while not progress.finished:
            if not progress.tasks[0].finished:
                progress.update(task1, advance=2)
                if progress.tasks[0].completed >= 100:
                    progress.start_task(task2)
            elif not progress.tasks[1].finished:
                progress.update(task2, advance=3)
                if progress.tasks[1].completed >= 100:
                    progress.start_task(task3)
            elif not progress.tasks[2].finished:
                progress.update(task3, advance=4)
            
            time.sleep(0.05)
            
    console.print(Panel("[bold green]SYSTEM READY - PREMIUM UNLOCK TOOL ACTIVATED[/bold green]", border_style="green", box=ROUNDED))
    time.sleep(1)

def animasi_sukses_unlock():
    """Animasi sukses dengan Rich"""
    console.clear()
    console.print(create_header())
    
    success_panel = Panel(
        Align.center(
            Text("🔓 BOOTLOADER UNLOCKED SUCCESSFULLY! 🔓\n\n", style="bold green") +
            Text("You can now flash custom ROMs.\nPlease backup your data.", style="white")
        ),
        box=DOUBLE,
        border_style="green",
        padding=(2, 4)
    )
    console.print(success_panel)

def get_initial_beijing_time():
    client = ntplib.NTPClient()
    beijing_tz = pytz.timezone("Asia/Shanghai")
    
    with console.status("[bold yellow]Synchronizing with Beijing Time...", spinner="earth") as status:
        for server in ntp_servers:
            try:
                response = client.request(server, version=3)
                ntp_time = datetime.fromtimestamp(response.tx_time, timezone.utc)
                beijing_time = ntp_time.astimezone(beijing_tz)
                console.print(f"[bold green]✓[/bold green] Time Synced: [cyan]{beijing_time.strftime('%Y-%m-%d %H:%M:%S.%f')}[/cyan]")
                return beijing_time
            except Exception as e:
                continue
    
    console.print("[bold red]Failed to connect to NTP servers![/bold red]")
    return None

def get_synchronized_beijing_time(start_beijing_time, start_timestamp):
    elapsed = time.time() - start_timestamp
    current_time = start_beijing_time + timedelta(seconds=elapsed)
    return current_time

def wait_until_target_time(start_beijing_time, start_timestamp, feed_time_shift):
    next_day = start_beijing_time + timedelta(days=1)
    feed_time_shift_1 = feed_time_shift / 1000
    target_time = next_day.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(seconds=feed_time_shift_1)
    
    console.print(Panel(
        f"[bold yellow]Target Time:[/bold yellow] [cyan]{target_time.strftime('%Y-%m-%d %H:%M:%S.%f')}[/cyan]\n"
        f"[bold yellow]Deviation:[/bold yellow] [cyan]{feed_time_shift:.2f} ms[/cyan]",
        title="[bold blue]Countdown Timer[/bold blue]",
        border_style="blue"
    ))
    
    with Live(refresh_per_second=10) as live:
        while True:
            current_time = get_synchronized_beijing_time(start_beijing_time, start_timestamp)
            time_diff = target_time - current_time
            
            if time_diff.total_seconds() <= 0:
                live.update(Panel("[bold green]TARGET TIME REACHED! EXECUTING...[/bold green]", border_style="green"))
                break
                
            # Create countdown display
            remaining = str(time_diff).split('.')
            ms = remaining[1][:3] if len(remaining) > 1 else "000"
            countdown_str = f"{remaining[0]}.{ms}"
            
            live.update(Panel(
                Align.center(f"[bold white size=20]{countdown_str}[/bold white size=20]"),
                title="[bold red]Waiting for Launch[/bold red]",
                border_style="red"
            ))
            
            if time_diff.total_seconds() > 1:
                time.sleep(0.1)
            else:
                time.sleep(0.001)

def generate_device_id():
    random_data = f"{random.random()}-{time.time()}"
    device_id = hashlib.sha1(random_data.encode('utf-8')).hexdigest().upper()
    return device_id

class HTTP11Session:
    def __init__(self):
        self.http = urllib3.PoolManager(
            maxsize=10,
            retries=True,
            timeout=urllib3.Timeout(connect=2.0, read=15.0),
            headers={}
        )

    def make_request(self, method, url, headers=None, body=None):
        try:
            request_headers = {}
            if headers:
                request_headers.update(headers)
                request_headers['Content-Type'] = 'application/json; charset=utf-8'
            
            if method == 'POST':
                if body is None:
                    body = '{"is_retry":true}'.encode('utf-8')
                request_headers['Content-Length'] = str(len(body))
                request_headers['Accept-Encoding'] = 'gzip, deflate, br'
                request_headers['User-Agent'] = 'okhttp/4.12.0'
                request_headers['Connection'] = 'keep-alive'
            
            response = self.http.request(
                method,
                url,
                headers=request_headers,
                body=body,
                preload_content=False
            )
            
            return response
        except Exception as e:
            console.print(f"[bold red]Network Error: {e}[/bold red]")
            return None

def check_unlock_status(session, cookie_value, device_id):
    try:
        url = "https://sgp-api.buy.mi.com/bbs/api/global/user/bl-switch/state"
        headers = {
            "Cookie": f"new_bbs_serviceToken={cookie_value};versionCode=500411;versionName=5.4.11;deviceId={device_id};"
        }
        
        with console.status("[bold cyan]Checking Account Status...", spinner="dots"):
            response = session.make_request('GET', url, headers=headers)
            
        if response is None:
            console.print("[bold red]Failed to get unlock status.[/bold red]")
            return False

        response_data = json.loads(response.data.decode('utf-8'))
        response.release_conn()

        if response_data.get("code") == 100004:
            console.print("[bold red]Cookie Expired! Please update token.txt[/bold red]")
            input("Press Enter to exit...")
            exit()

        data = response_data.get("data", {})
        is_pass = data.get("is_pass")
        button_state = data.get("button_state")
        deadline_format = data.get("deadline_format", "")

        status_table = Table(show_header=False, box=ROUNDED)
        status_table.add_column("Key", style="bold cyan")
        status_table.add_column("Value", style="white")

        if is_pass == 4:
            if button_state == 1:
                status_table.add_row("Status", "[green]Ready to Apply[/green]")
                console.print(status_table)
                return True
            elif button_state == 2:
                status_table.add_row("Status", f"[yellow]Locked until {deadline_format}[/yellow]")
                console.print(status_table)
                if console.input("Continue anyway? (y/n): ").lower() in ['y', 'yes']:
                    return True
                else:
                    exit()
            elif button_state == 3:
                status_table.add_row("Status", "[red]Account < 30 days old[/red]")
                console.print(status_table)
                if console.input("Continue anyway? (y/n): ").lower() in ['y', 'yes']:
                    return True
                else:
                    exit()
        elif is_pass == 1:
            animasi_sukses_unlock()
            console.print(f"[bold green]Already approved until {deadline_format}[/bold green]")
            input("Press Enter to exit...")
            exit()
        else:
            console.print("[bold red]Unknown Status[/bold red]")
            exit()
            
    except Exception as e:
        console.print(f"[bold red]Error checking status: {e}[/bold red]")
        return False

def main():
    animasi_startup()
    
    # Input Token Line
    console.print(Panel("Please enter the line number from token.txt to use", title="[bold cyan]Token Selection[/bold cyan]", border_style="cyan"))
    try:
        token_number = int(console.input("[bold green]Token Line Number > [/bold green]"))
    except ValueError:
        console.print("[bold red]Invalid input![/bold red]")
        return

    console.clear()
    console.print(create_header())
    
    try:
        token = linecache.getline("token.txt" , token_number).strip()
        feedtime = float(linecache.getline("timeshift.txt" , token_number).strip())
        
        if not token:
            console.print("[bold red]Token not found on that line![/bold red]")
            return
            
    except Exception as e:
        console.print(f"[bold red]Error reading files: {e}[/bold red]")
        return

    cookie_value = token
    device_id = generate_device_id()
    session = HTTP11Session()

    console.print(Panel(
        f"Token Line: {token_number}\nDevice ID: {device_id}\nTime Shift: {feedtime}ms",
        title="[bold blue]Configuration[/bold blue]",
        border_style="blue"
    ))

    if check_unlock_status(session, cookie_value, device_id):
        start_beijing_time = get_initial_beijing_time()
        if start_beijing_time is None:
            return

        start_timestamp = time.time()
        wait_until_target_time(start_beijing_time, start_timestamp, feedtime)

        url = "https://sgp-api.buy.mi.com/bbs/api/global/apply/bl-auth"
        headers = {
            "Cookie": f"new_bbs_serviceToken={cookie_value};versionCode=500411;versionName=5.4.11;deviceId={device_id};"
        }

        console.print("[bold magenta]Starting Request Loop...[/bold magenta]")
        
        try:
            while True:
                request_time = get_synchronized_beijing_time(start_beijing_time, start_timestamp)
                console.print(f"[grey50]Sending request at {request_time.strftime('%H:%M:%S.%f')}[/grey50]")
                
                response = session.make_request('POST', url, headers=headers)
                if response is None:
                    continue

                response_time = get_synchronized_beijing_time(start_beijing_time, start_timestamp)
                
                try:
                    response_data = response.data
                    response.release_conn()
                    json_response = json.loads(response_data.decode('utf-8'))
                    code = json_response.get("code")
                    data = json_response.get("data", {})

                    if code == 0:
                        apply_result = data.get("apply_result")
                        if apply_result == 1:
                            console.print("[bold green]APPROVED! Checking status...[/bold green]")
                            check_unlock_status(session, cookie_value, device_id)
                            break
                        elif apply_result == 3:
                            deadline = data.get("deadline_format", "Unknown")
                            console.print(f"[bold red]Limit Reached. Try again {deadline}[/bold red]")
                            break
                        elif apply_result == 4:
                            deadline = data.get("deadline_format", "Unknown")
                            console.print(f"[bold red]Blocked until {deadline}[/bold red]")
                            break
                    elif code == 100001:
                        console.print(f"[bold red]Request Error: {json_response}[/bold red]")
                    elif code == 100003:
                        console.print("[bold green]Likely Approved! Checking...[/bold green]")
                        check_unlock_status(session, cookie_value, device_id)
                        break
                    else:
                        console.print(f"[yellow]Unknown Code {code}: {json_response}[/yellow]")

                except Exception as e:
                    console.print(f"[bold red]Error parsing response: {e}[/bold red]")
                    continue

        except KeyboardInterrupt:
            console.print("\n[bold yellow]Process Interrupted by User[/bold yellow]")
        except Exception as e:
            console.print(f"[bold red]Fatal Error: {e}[/bold red]")
            
    console.print(Panel("[bold green]Thank you for using this tool![/bold green]", border_style="green"))

if __name__ == "__main__":
    main()