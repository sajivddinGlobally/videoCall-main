import asyncio

waiting = asyncio.Queue()
pairs = {}

async def match(ws):
    if waiting.empty():
        await waiting.put(ws)
        return None

    partner = await waiting.get()
    pairs[ws] = partner
    pairs[partner] = ws
    return partner

def get_partner(ws):
    return pairs.get(ws)

def remove(ws):
    partner = pairs.pop(ws, None)
    if partner:
        pairs.pop(partner, None)
