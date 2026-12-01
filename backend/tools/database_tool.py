def equipment_status(equipment_id: str):
    """Read fictional equipment telemetry for a demonstration."""
    return {"equipment_id":"M101","temperature_c":89,"vibration_mm_s":7.2,"source":"synthetic demo telemetry"} if equipment_id.upper()=="M101" else {"error":"Unknown equipment"}
