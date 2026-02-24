from ws.matchmaker import match, get_partner, remove

async def websocket_handler(ws):
    await ws.accept()
    partner = await match(ws)

    if partner:
        await ws.send_text("CONNECTED")
        await partner.send_text("CONNECTED")

    try:
        while True:
            msg = await ws.receive_text()
            p = get_partner(ws)
            if p:
                await p.send_text(msg)
    except:
        remove(ws)
