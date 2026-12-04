#!/usr/bin/env python3
"""
Sincronizador automático del Horario Oficial de Mawaqit
Mezquita Arrahma — Palma de Mallorca (ID Mawaqit: 22839)
URL: https://mawaqit.net/es/mezquita-rahma-palma-de-mallorca-07005-spain
"""

import json
import re
import urllib.request
import sys
import os
from datetime import date, datetime, timezone

MAWAQIT_URL = "https://mawaqit.net/es/mezquita-rahma-palma-de-mallorca-07005-spain"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MAIN_JS = os.path.join(SCRIPT_DIR, "assets", "main.js")
HORARIO_HTML = os.path.join(SCRIPT_DIR, "assets", "horario-mensual.html")
DATA_JSON = os.path.join(SCRIPT_DIR, "assets", "mawaqit-data.json")


def fetch_mawaqit():
    print(f"📡 Conectando con Mawaqit: {MAWAQIT_URL} ...")
    req = urllib.request.Request(
        MAWAQIT_URL,
        headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        },
    )
    with urllib.request.urlopen(req, timeout=15) as res:
        html = res.read().decode("utf-8")

    m = re.search(r"let confData = ({.*?});", html)
    if not m:
        raise ValueError("No se encontró 'confData' en la respuesta HTML de Mawaqit.")

    return json.loads(m.group(1))


def has_schedule_changed(conf):
    """Comprueba si calendar, jumua o iqama_calendar cambiaron respecto al JSON local."""
    if not os.path.exists(DATA_JSON):
        return True
    try:
        with open(DATA_JSON, "r", encoding="utf-8") as f:
            local = json.load(f)
    except Exception:
        return True

    if local.get("calendar") != conf.get("calendar", []):
        return True
    if local.get("jumua") != conf.get("jumua", "14:00"):
        return True
    if local.get("iqama_calendar") != conf.get("iqamaCalendar", []):
        return True
    return False


def update_embedded_calendar(filepath, end_marker, calendar_js_str, label):
    if not os.path.exists(filepath):
        print(f"⚠️ {filepath} no encontrado.")
        return False
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    start_marker = "const MAWAQIT_CALENDAR = ["
    idx1 = content.find(start_marker)
    idx2 = content.find(end_marker)
    if idx1 == -1 or idx2 == -1:
        print(f"⚠️ No se encontraron los marcadores de MAWAQIT_CALENDAR en {label}")
        return False

    updated = content[:idx1] + calendar_js_str + content[idx2 + 2:]
    if updated == content:
        print(f"ℹ️ {label} ya estaba actualizado.")
        return False

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(updated)
    print(f"✅ {label} actualizado con éxito.")
    return True


def save_json(conf):
    data = {
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mosque_name": conf.get("name", "مسجد الرحمة - PALMA DE MALLORCA"),
        "timezone": conf.get("timezone", "Europe/Madrid"),
        "jumua": conf.get("jumua", "14:00"),
        "today_times": conf.get("times", []),
        "today_shuruq": conf.get("shuruq", ""),
        "iqama_calendar": conf.get("iqamaCalendar", []),
        "calendar": conf.get("calendar", []),
    }
    with open(DATA_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✅ {DATA_JSON} generado con éxito.")


def main():
    force = "--force" in sys.argv
    try:
        conf = fetch_mawaqit()
        calendar = conf.get("calendar", [])
        if len(calendar) != 12:
            raise ValueError(f"Se esperaban 12 meses de calendario, se obtuvieron {len(calendar)}")

        cal_str = "const MAWAQIT_CALENDAR = [\n"
        for i, m in enumerate(calendar):
            cal_str += "    " + json.dumps(m) + (",\n" if i < len(calendar) - 1 else "\n")
        cal_str += "];"

        main_changed = update_embedded_calendar(
            MAIN_JS, "];\n// Prayer names mapped to calendar indices", cal_str, "assets/main.js"
        )
        horario_changed = update_embedded_calendar(
            HORARIO_HTML, "];\n\n        const MONTH_NAMES = [", cal_str, "assets/horario-mensual.html"
        )
        json_changed = force or has_schedule_changed(conf)

        if json_changed:
            save_json(conf)
        else:
            print("ℹ️ assets/mawaqit-data.json sin cambios en horarios, Yumuah ni Iqama.")

        today = date.today()
        today_times = calendar[today.month - 1].get(str(today.day), [])
        if main_changed or horario_changed or json_changed:
            print("\n🎉 Sincronización oficial de Mawaqit completada con cambios.")
        else:
            print("\n✅ Todo está ya sincronizado con Mawaqit (sin cambios).")

        if len(today_times) == 6:
            print(
                f"   - Rezos hoy ({today.isoformat()}): Fajr {today_times[0]} | Shuruq {today_times[1]} | "
                f"Dhuhr {today_times[2]} | Asr {today_times[3]} | Maghrib {today_times[4]} | Isha {today_times[5]}"
            )
        print(f"   - Yumuah: {conf.get('jumua', '14:00')}")
    except Exception as e:
        print(f"❌ Error al sincronizar con Mawaqit: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
