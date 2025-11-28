def generate_tictoc_ned(num_tic, num_toc):
    with open("topo.ned", "w") as file:
        file.write("// This file is the NED file for the TicToc9 simulation.\n")
        file.write("// It defines the network with Tic9 and Toc9 modules.\n\n")
        
        # Import statements
        file.write("import ned.IdealChannel;\n\n")
        
        # Tic9 module definition
        file.write("simple Tic9\n")
        file.write("{\n")
        file.write("    parameters:\n")
        file.write("        @display(\"i=block/routing\");\n")
        file.write("    gates:\n")
        file.write("        input in[];\n")
        file.write("        output out[];\n")
        file.write("        input in_c[];\n")
        file.write("        output out_c[];\n")
        file.write("}\n\n")
        
        # Toc9 module definition
        file.write("simple Toc9\n")
        file.write("{\n")
        file.write("    parameters:\n")
        file.write("        @display(\"i=block/process\");\n")
        file.write("    gates:\n")
        file.write("        input in[];\n")
        file.write("        output out[];\n")
        file.write("}\n\n")
        
        # Network definition
        file.write("network Network\n")
        file.write("{\n")
        file.write("    @display(\"bgb=555,405\");\n")
        file.write("    submodules:\n")
        
        # Add Tic9 modules
        for i in range(num_tic):
            file.write(f"        tic{i}: Tic9 {{ @display(\"i=,cyan;p={58+i*220},238\"); }}\n")
            
        # Add Toc9 modules
        for i in range(num_toc):
            file.write(f"        toc{i}: Toc9 {{ @display(\"i=,gold;p={81+i*73},100\"); }}\n")
            
        file.write("\n")
        file.write("    connections:")
        file.write("\n")
        # Connections
        for i in range(num_tic):
            for j in range(num_toc):
                file.write(f"       tic{i}.out++ --> {{  delay = 200ms; }} --> toc{j}.in++;\n")
                file.write(f"       toc{j}.out++ --> {{  delay = 200ms; }} --> tic{i}.in++;\n")
                
        # Additional connections for tic and toc communication
        for i in range(num_tic):
            for j in range(i+1,num_tic):
                file.write(f"       tic{i}.out_c++ --> {{  delay = 200ms; }} --> tic{(j)%num_tic}.in_c++;\n")
                file.write(f"       tic{j}.out_c++ --> {{  delay = 200ms; }} --> tic{(i)%num_toc}.in_c++;\n")
            
        file.write("}\n")

# Get user input for number of Tic9 and Toc9 modules
num_tic = int(input("Enter the number of Clinet modules: "))
num_toc = int(input("Enter the number of Server modules: "))

# Generate tictoc9.ned file
generate_tictoc_ned(num_tic, num_toc)
