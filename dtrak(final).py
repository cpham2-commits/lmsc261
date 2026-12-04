import requests
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

root = ctk.CTk()
root.geometry("750x650")
root.configure(fg_color="#39FF14")
root.title('dtrak')

url = 'https://api.deezer.com/search/track'

grid_frame = ctk.CTkFrame(root)
grid_frame.pack(pady=20, padx=20, fill="both", expand=True)

track_entry = ctk.CTkEntry(grid_frame, placeholder_text="track name")
track_entry.pack(pady=10, padx=15, fill="x", expand=True)
artist_entry = ctk.CTkEntry(grid_frame, placeholder_text="artist name")
artist_entry.pack(pady=10, padx=15, fill="x", expand=True)

def search():
    track_name = track_entry.get()
    artist_name = artist_entry.get()
    params = {
        'q' : f'track:"{track_name}" artist:"{artist_name}"'
    }
    response = requests.get(url, params=params)
    data = response.json()
    if data['total'] > 0:
        track_info = data['data'][0]
        track_id = track_info['id']
        track_url = f"https://api.deezer.com/track/{track_id}"

        response = requests.get(track_url)
        track_data = response.json()

        format_and_print(track_data)

    else:
        result_text.insert("end", "No results found.\n")

def get_track_info(track_name, artist_name):
    params = {
        'q' : f'track:"{track_name}" artist:"{artist_name}"'
    }
    response = requests.get(url, params=params)
    if response.status_code != 200:
        result_text.insert("end", f"Error: {response.status_code}\n")
        return
    try:
        data = response.json()
    except ValueError:
        result_text.insert("end", "Error: Unable to parse JSON response.\n")
        return
    if data.get('total', 0) > 0:
        track_info = data['data'][0]
        track_id = track_info['id']
        track_url = f"https://api.deezer.com/track/{track_id}"

        response = requests.get(track_url)
        track_data = response.json()

        format_and_print(track_data)

    else:
        result_text.insert("end", "No results found.\n")

get_track_info_button = ctk.CTkButton(root, text="Get Track Info", command=lambda: get_track_info(track_entry.get(), artist_entry.get()))
get_track_info_button.pack(pady=10, padx=20)

result_text = ctk.CTkTextbox(root, width=700, height=500)
result_text.pack(pady=10, padx=20, fill="both", expand=True)  

def format_and_print(data):
        title = data['title']
        artist = data['artist']['name']
        album = data['album']['title']
        bpm = data.get('bpm') or 'N/A'
        duration = data.get('duration', 'N/A')
        release_date = data.get('release_date', 'N/A')
        result_text.insert("end", f'Track: {title}\nArtist: {artist}\nAlbum: {album}\nBPM: {bpm}\nDuration: {duration} seconds\nrelease date: {release_date}\n')
        album_id = data['album']['id']
        album_url = f"https://api.deezer.com/album/{album_id}"
        response = requests.get(album_url)
        album_data = response.json()
        label = album_data.get('label', 'N/A')
        genres = album_data.get('genres', {}).get('data', [])
        result_text.insert("end", f"Record label: {label}\n")
        for genre in genres:
            result_text.insert("end", f"Genre: {genre['name']}\n")

root.mainloop()
