from pathlib import Path
import shutil


script_dir = Path(__file__).resolve().parent.parent.parent


def run(attributes, flags):
     if "-bob" in flags:
         print("The bob is in me")
         return True
        
     if attributes.get("tangy")  and attributes.get("tangy") == "sauce":
            print("Worse sauce")
            return True
       
     if attributes.get("mild") and attributes.get("mild") == "sauce":
          print("Better sauce")
          return True
         
     if "-kill" in flags:
          print("Self destructing")
          shutil.rmtree(script_dir / "installed" / "sponge")
          