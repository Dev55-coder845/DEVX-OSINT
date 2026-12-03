import os
import phonenumbers
from phonenumbers import geocoder, carrier, timezone
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

os.system("clear")
os.system("figlet DEVX")

console.print(Panel(
    "[bold red]ADVANCED OSINT INTELLIGENCE[/bold red]\n"
    "Created & Powered by Devendra Mulewa\n"
    "Version: 1.0 | Personal Security Audit",
    border_style="red"
))

number = console.input(
    "[bold red]Enter your own phone number (+91): [/]"
)

try:
    phone = phonenumbers.parse(number, None)

    if not phonenumbers.is_valid_number(phone):
        console.print("[red]Invalid phone number.[/]")
        raise SystemExit(1)

    number_type = phonenumbers.PhoneNumberType.to_string(
        phonenumbers.number_type(phone)
    )

    results = {
        "Status": "VALID",
        "Country Code": f"+{phone.country_code}",
        "Region": phonenumbers.region_code_for_number(phone),
        "Country": geocoder.description_for_number(phone, "en"),
        "Original Carrier": carrier.name_for_number(phone, "en") or "Unknown",
        "Timezone": ", ".join(timezone.time_zones_for_number(phone)),
        "Number Type": number_type,
        "International Format": phonenumbers.format_number(
            phone,
            phonenumbers.PhoneNumberFormat.INTERNATIONAL
        ),
        "National Format": phonenumbers.format_number(
            phone,
            phonenumbers.PhoneNumberFormat.NATIONAL
        )
    }

    table = Table(
        title="DEVX INTELLIGENCE REPORT",
        border_style="red"
    )

    table.add_column("Information", style="bold red")
    table.add_column("Result", style="white")

    for key, value in results.items():
        table.add_row(key, str(value))

    console.print(table)
    console.print("[green][+] Analysis completed.[/]")
    console.print("[yellow]Metadata only. Not live tracking.[/]")

except phonenumbers.NumberParseException:
    console.print("[red]Use international format with country code.[/]")
