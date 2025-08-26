filename= input("Enter the filename yoy want to read: ")
try:
    with open(filename,"r") as f:
        content=f.read()
        print(content)
 

except FileNotFoundError:
    print(f"❌ Error: The file '{filename}' does not exist.")
except PermissionEroutror:
    print(f"❌ Error: You don't have permission to read '{filename}'.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
