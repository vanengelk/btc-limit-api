from fastapi import FastAPI, Request
import statistics, time, hashlib

app = FastAPI()

@app.get("/snapshot")
def snapshot():
    spot_ticks = [109160, 109175, 109180, 109170, 109175]
    spot_median = statistics.median(spot_ticks)
    atr_abs = 4200
    atr_pct = atr_abs / spot_median
    return {
        "market": "BTCUSD",
        "spot_median": spot_median,
        "spot_ticks": spot_ticks,
        "atr_abs": atr_abs,
        "atr_pct": atr_pct,
        "tick_size": 0.5,
        "version": "1.0.0",
        "timestamp": time.time(),
    }

@app.post("/recommend")
async def recommend(req: Request):
    body = await req.json()
    spot = body["snapshot"]["spot_median"]
    atr = body["snapshot"]["atr_abs"]
    z = 0.52
    limit_price = round((spot - z * atr) / 0.5) * 0.5
    distance_abs = spot - limit_price
    distance_pct = distance_abs / spot
    return {
        "mode": "single",
        "status": "OK",
        "recommendations": [{
            "p_hit": 0.70,
            "limit_price": limit_price,
            "distance_abs": distance_abs,
            "distance_pct": distance_pct,
            "rounding_applied": True
        }],
        "rationale": f"spot={spot}, ATR={atr}, z=0.52",
        "inputs_hash": hashlib.sha1(str(body).encode()).hexdigest(),
        "version": "1.0.0"
    }
