import random


# ==========================================
# INITIAL TOURIST DATA
# ==========================================

tourists = []

for i in range(1, 11):

    tourists.append({
        "id": i,
        "name": f"Tourist {i}",

        # Around Ooty / Coonoor
        "latitude": 11.34 + random.uniform(-0.02, 0.02),
        "longitude": 76.78 + random.uniform(-0.02, 0.02),

        # Normal health values
        "heart_rate": random.randint(65, 95),
        "temperature": round(random.uniform(36.2, 37.2), 1),

        # Battery
        "battery": random.randint(60, 100),

        # SOS
        "sos": False
    })


# ==========================================
# UPDATE SIMULATION
# ==========================================

def update_tourists():

    for tourist in tourists:

        # ----------------------------------
        # RANDOMLY SELECT A CONDITION
        # ----------------------------------

        chance = random.random()


        # ==================================
        # 85% - SAFE
        # ==================================

        if chance < 0.85:

            tourist["heart_rate"] = random.randint(
                65, 100
            )

            tourist["temperature"] = round(
                random.uniform(36.2, 37.4),
                1
            )

            tourist["sos"] = False


        # ==================================
        # 12% - WARNING
        # ==================================

        elif chance < 0.97:

            warning_type = random.choice([
                "heart",
                "temperature",
                "battery"
            ])


            if warning_type == "heart":

                tourist["heart_rate"] = random.randint(
                    105, 120
                )

                tourist["temperature"] = round(
                    random.uniform(36.5, 37.7),
                    1
                )

                tourist["sos"] = False


            elif warning_type == "temperature":

                tourist["heart_rate"] = random.randint(
                    80, 105
                )

                tourist["temperature"] = round(
                    random.uniform(37.8, 38.5),
                    1
                )

                tourist["sos"] = False


            else:

                tourist["heart_rate"] = random.randint(
                    70, 100
                )

                tourist["temperature"] = round(
                    random.uniform(36.3, 37.4),
                    1
                )

                # Low battery
                tourist["battery"] = random.randint(
                    10, 20
                )

                tourist["sos"] = False


        # ==================================
        # 3% - EMERGENCY
        # ==================================

        else:

            emergency_type = random.choice([
                "heart",
                "temperature",
                "sos"
            ])


            if emergency_type == "heart":

                tourist["heart_rate"] = random.randint(
                    135, 160
                )

                tourist["temperature"] = round(
                    random.uniform(37.0, 38.0),
                    1
                )

                tourist["sos"] = False


            elif emergency_type == "temperature":

                tourist["heart_rate"] = random.randint(
                    100, 125
                )

                tourist["temperature"] = round(
                    random.uniform(39.0, 40.5),
                    1
                )

                tourist["sos"] = False


            else:

                tourist["heart_rate"] = random.randint(
                    100, 150
                )

                tourist["temperature"] = round(
                    random.uniform(36.5, 38.0),
                    1
                )

                tourist["sos"] = True


        # ==================================
        # BATTERY RECOVERY / DRAIN
        # ==================================

        if tourist["battery"] > 0:

            # Small battery drain
            if random.random() < 0.3:

                tourist["battery"] = max(
                    0,
                    tourist["battery"] - 1
                )


        # ==================================
        # RANDOM MOVEMENT
        # ==================================

        tourist["latitude"] += random.uniform(
            -0.0005,
            0.0005
        )

        tourist["longitude"] += random.uniform(
            -0.0005,
            0.0005
        )


    return tourists