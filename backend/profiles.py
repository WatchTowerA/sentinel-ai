INVESTOR_PROFILES = {
    "Balanced": {
        "fortress": 0.30,
        "growth": 0.25,
        "momentum": 0.20,
        "valuation": 0.15,
        "risk": 0.10
    },

    "Conservative": {
        "fortress": 0.35,
        "growth": 0.10,
        "momentum": 0.05,
        "valuation": 0.25,
        "risk": 0.25
    },

    "Growth": {
        "fortress": 0.20,
        "growth": 0.35,
        "momentum": 0.25,
        "valuation": 0.10,
        "risk": 0.10
    },

    "Speculative": {
        "fortress": 0.10,
        "growth": 0.30,
        "momentum": 0.35,
        "valuation": 0.05,
        "risk": 0.20
    }
}


def get_profile_weights(profile_name):
    return INVESTOR_PROFILES.get(profile_name, INVESTOR_PROFILES["Balanced"])