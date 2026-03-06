from indicators import get_data, calculate_indicators, calculate_camarilla
from tg_sender import send

last_signal = None


def check_signals():

    global last_signal

    df = get_data()
    df = calculate_indicators(df)

    # ==============================
    # CAMARILLA PIVOT LEVELS
    # ==============================

    pivot,r1,r2,r3,r4,s1,s2,s3,s4 = calculate_camarilla()

    print("\n------ CAMARILLA LEVELS ------")
    print("Pivot :", pivot)
    print("R1    :", r1)
    print("R2    :", r2)
    print("R3    :", r3)
    print("R4    :", r4)
    print("S1    :", s1)
    print("S2    :", s2)
    print("S3    :", s3)
    print("S4    :", s4)
    print("------------------------------")


    # ==============================
    # LAST MARKET DATA
    # ==============================

    last = df.iloc[-1]
    prev = df.iloc[-2]

    price = last["Close"]

    macd = last["macd"]
    signal = last["macd_signal"]

    bb_upper = last["bb_upper"]
    bb_middle = last["bb_middle"]
    bb_lower = last["bb_lower"]

    # ==============================
    # PRINT BOLLINGER VALUES
    # ==============================

    print("\n------ BOLLINGER BANDS ------")
    print("Upper  :", round(bb_upper,2))
    print("Middle :", round(bb_middle,2))
    print("Lower  :", round(bb_lower,2))
    print("-----------------------------")


    # ==============================
    # BULLISH BREAKOUT
    # ==============================

    if price > bb_upper and macd > signal and price > pivot:

        if last_signal != "bull":

            send(f"""
🚀 NIFTY BULLISH BREAKOUT

Price : {round(price,2)}
Above Bollinger Band
MACD Bullish Momentum
Above Pivot
""")

            last_signal = "bull"


    # ==============================
    # BEARISH BREAKDOWN
    # ==============================

    if price < bb_lower and macd < signal and price < pivot:

        if last_signal != "bear":

            send(f"""
🔻 NIFTY BEARISH BREAKDOWN

Price : {round(price,2)}
Below Bollinger Band
MACD Bearish Momentum
Below Pivot
""")

            last_signal = "bear"