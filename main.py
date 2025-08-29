import pandas as pd
import os

CSV_FILE = os.path.join(os.path.dirname(__file__), "places.csv")

def load_data():
    return pd.read_csv(CSV_FILE)

def list_places():
    df = load_data()
    print(df[['id','name','city','type','rating']])

def search_places(term):
    df = load_data()
    mask = df['name'].str.contains(term, case=False) | df['city'].str.contains(term, case=False)
    print(df[mask][['id','name','city','type','rating']])

def filter_places(t):
    df = load_data()
    print(df[df['type'].str.lower() == t.lower()][['id','name','city','rating']])

def add_place():
    df = load_data()
    new_id = df['id'].max() + 1 if not df.empty else 1
    name = input("Name: ")
    city = input("City: ")
    state = input("State/Country: ")
    type_ = input("Type: ")
    rating = input("Rating: ")
    desc = input("Description: ")
    new = pd.DataFrame([[new_id,name,city,state,type_,rating,desc]],
                       columns=df.columns)
    df = pd.concat([df,new], ignore_index=True)
    df.to_csv(CSV_FILE, index=False)
    print("Place added!")

def view_place(pid):
    df = load_data()
    row = df[df['id']==int(pid)]
    if row.empty:
        print("Not found.")
    else:
        print(row.to_string(index=False))

def help_menu():
    print("Commands: list | search <term> | filter <type> | add | view <id> | help | exit")

def main():
    print("Tourist Places CLI (pandas)")
    help_menu()
    while True:
        cmd = input("> ").strip().split()
        if not cmd: continue
        if cmd[0]=='list': list_places()
        elif cmd[0]=='search' and len(cmd)>1: search_places(" ".join(cmd[1:]))
        elif cmd[0]=='filter' and len(cmd)>1: filter_places(" ".join(cmd[1:]))
        elif cmd[0]=='add': add_place()
        elif cmd[0]=='view' and len(cmd)>1: view_place(cmd[1])
        elif cmd[0]=='help': help_menu()
        elif cmd[0] in ('exit','quit'): break
        else: print("Unknown command.")
if __name__=='__main__':
    main()
