power_sdm = {
    "0x00": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 250 #lectura de voltaje de fase L1 con alarma en 250v
    },
    "0x02": {"phase": "L2", "data_format": "Float32", "alarm_threshold": 250 #lectura de voltaje de fase L2 con alarma en 250v
    },
    "0x06": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 100 #lectura de corriente de fase L1 con alarma en 100v
    },
    "0x46": {"phase": "System", "data_format": "Float32", "alarm_threshold": 52 #lectura de frecuencia del sistema con alarma en 52Hz
    }
}
