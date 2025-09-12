import serial
import time

def open_serial(port, baudrate=9600, timeout=1):
    """Open and return a serial connection."""
    ser = serial.Serial(port, baudrate, timeout=timeout)
    time.sleep(2)  # wait for connection to establish
    return ser

def send_scpi_command(ser, command):
    """Send an SCPI command and return the response."""
    if not command.endswith("\n"):
        command += "\n"  # SCPI commands usually end with newline
    
    ser.write(command.encode())
    #time.sleep(0.1)  # small delay to allow processing

    response = ser.readlines()  # read all available lines
    return [line.decode(errors="ignore").strip() for line in response]

if __name__ == "__main__":
    # Change COM port and baudrate to match your instrument
    port = "COM6"
    baudrate = 9600
    
    try:
        ser = open_serial(port, baudrate)
        print(f"Connected to {port} at {baudrate} baud.")
            
            
        #first configure the instrument range/compliance/ forcev or forceI
        #forceV
        #CMD_LIST = ['OUTPut:STATe 0', 'SOURCe:VOLTage:RANGe:AUTO 1', 'SOURce:FUNCtion VOLT', 'SENSe:FUNCtion "CURR:DC"', 'SENSe:CURRent:RANGe:AUTO 1', 'SENSe:CURRent:PROTection 0.01']
        
        #forceI
        CMD_LIST = ['OUTPut:STATe 0', 'SOURCe:CURRent:RANGe:AUTO 1', 'SOURce:FUNCtion CURR', 'SENSe:FUNCtion "VOLT:DC"', 'SENSe:VOLTage:RANGe:AUTO 1', 'SENSe:VOLTage:PROTection 5']
        
        for cmd in CMD_LIST:
            print(cmd)
            print(send_scpi_command(ser, cmd))
                
        
        #here is the measurment sequence:
        #custom force v
        #CMD_LIST = ['SOURce:VOLTage 2.5','OUTPut:STATe 1', "MEASure:CURRent?", 'SOURce:VOLTage 5', "MEASure:CURRent?"]
        
        #custom force i
        CMD_LIST = ['SOURce:CURRent 0.0001','OUTPut:STATe 1', "MEASure:VOLTage?", 'SOURce:CURRent 0.0003', "MEASure:VOLTage?",'OUTPut:STATe 0']
        
        for cmd in CMD_LIST:
            print(cmd)
            print(send_scpi_command(ser, cmd))
        
        
        ser.close()
            
        #    
            

       # while True:
       #     cmd = input("SCPI> ")
       #     if cmd.lower() in ["exit", "quit"]:
       #         break

       #     response = send_scpi_command(ser, cmd)
       #     if response:
       #         print("Response:")
       #         for line in response:
       #             print("  " + line)
       #     else:
       #         print("No response.")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()
            print("Serial connection closed.")