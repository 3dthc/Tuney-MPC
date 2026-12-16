#!/usr/bin/env python3
"""Tuney skin touch-up, run by gen_vst.py after the skin is built (vst.json "skin_post"):

    python3 skin_post.py "<skin dir>"

Raises the selectors' value text (the Voice / Key / Scale / Theme fields MPC writes into) from the builder's fixed
26 to FIELD_TEXT, so it reads from a distance. Then adds the Akai SDK widgets the layout file has no word for, where
tools/make_skin_art.py put them (skin_widgets.json): a level Meter either side of the dial, and on the GRAPH page two
Plotters (the sung pitch and the tuned pitch, with history) and two more Meters. MPC draws all of them itself from the
level_in / level_out / pitch_in / pitch_out parameters, which the engine moves. Fails if it doesn't find what it
expects, so a builder change can't silently undo it.
"""
import json
import os
import shutil
import sys

FIELD_TEXT = 34.0   # MPC font height (ascent + descent: about 22 px letters); tools/make_skin_art.py sizes the fields (50 px) for it

here = os.path.dirname(os.path.abspath(__file__))
skin = sys.argv[1]
d = os.path.join(skin, "Plugin Skins") if os.path.isdir(os.path.join(skin, "Plugin Skins")) else skin
path = os.path.join(d, "TUI.json")
tui = json.load(open(path))
wid = json.load(open(os.path.join(here, "skin_widgets.json")))
keys = [p["key"] for p in json.load(open(os.path.join(here, "params.json")))["params"]]
changed = 0


def walk(o):
    global changed
    if isinstance(o, dict):
        if str(o.get("key", "")).startswith("shPopField"):
            for c in o.get("value", {}).get("componentsData", []):
                cd = c.get("componentData", {})
                if cd.get("type") == "Label" and cd.get("data", {}).get("type") == "Value":
                    cd["data"]["textStyle"]["font"]["height"] = FIELD_TEXT
                    changed += 1
        for v in o.values():
            walk(v)
    elif isinstance(o, list):
        for v in o:
            walk(v)


walk(tui)
if not changed:
    sys.exit("skin_post.py: no selector fields found in %s" % path)


def par(key):
    return "Parameter %d" % keys.index(key)


def sub(type_, data, box, name):
    return {"version": 2, "componentData": {"version": 1, "name": name, "type": type_, "data": data},
            "handle remapping": {"version": 1, "map": []},
            "bounds": {"version": 2, "acceptsHWFocus": "No", "showWhenDataModelInvalid": "Show", "whenVisible": "Always",
                       "boundsType": "Absolute", "bounds": "%d %d %d %d" % tuple(box), "additionalInvalidatingHandles": []}}


def meter(key, x, y, h):
    """SDK Meter (ui-reference 6.15, version 3): the lit picture revealed up to the level, a white peak-hold line"""
    off, on = "meter_%d_off.png" % h, "meter_%d_on.png" % h
    for f in (off, on):
        shutil.copy(os.path.join(here, "images", f), os.path.join(d, f))
    return sub("Meter", {"version": 3, "direction": "Up", "invert": False, "inactiveImage": off, "peakImage": on,
                         "peakHandle": par(key), "peakHoldHandle": "Hold/" + par(key), "peakHoldSize": 2,
                         "peakHoldColour": "d9ffffff"}, (x, y, wid["meter_w"], h), "Meter")


def plotter(key, colour, width):
    """SDK Plotter (ui-reference 6.16, version 2): the value as a line that scrolls left, the last 8 seconds"""
    clear = "00000000"
    return sub("Plotter", {"version": 2, "backgroundColour": clear, "drawLine": True, "lineDirection": "Up", "tightClip": True,
                           "lineColourStart": colour, "lineColourEnd": colour, "horizLineGradient": False, "lineWidth": width,
                           "fillColourStart": clear, "fillColourEnd": clear, "horizFillGradient": False, "fillZero": 0.0,
                           "dataHandle": par(key), "dataMin": 0.0, "dataMax": 1.0, "drawHistory": True,
                           "historyDirection": "Left", "historyColour1": colour, "historyColour2": colour,
                           "historyTime": 8.0, "historySkipFrames": 2}, wid["graph"], "Plotter")


defs = tui["pageData"]["componentDefinitions"]["localComponentDefinitions"]
page = {x["key"]: x["value"]["componentsData"] for x in defs if "|" in x["key"]}
if "TUNEY|TUNEY" not in page or "GRAPH|GRAPH" not in page:
    sys.exit("skin_post.py: no TUNEY or GRAPH page in %s (pages: %s)" % (path, ", ".join(page)))
page["TUNEY|TUNEY"] += [meter(k, x, y, h) for k, x, y, h in wid["main"]]
page["GRAPH|GRAPH"] += [plotter("pitch_in", wid["sung"], 2.0), plotter("pitch_out", wid["tuned"], 3.0)]
page["GRAPH|GRAPH"] += [meter(k, x, y, h) for k, x, y, h in wid["graph_meters"]]
json.dump(tui, open(path, "w"), indent=1)
print("skin_post.py: %d selector values set to %g; 4 meters and 2 plotters added" % (changed, FIELD_TEXT))
