import requests
import json
CHANNEL_HANDLE = 'MrBeast'
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path='./.env') 

API_KEY=os.getenv("API_KEY")

def get_playlist_id(channel_handle, api_key):
    url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={channel_handle}&key={api_key}"
    response = requests.get(url)
    data = response.json()
    #uploads_playlist_id = data.items[0].ContentDetails.relatedPlaylists.uploads
    channel_playlist = data["items"][0]
    upload_playlist_id =channel_playlist["contentDetails"]["relatedPlaylists"]["uploads"]
    return upload_playlist_id

 
#uploads_playlist_id = data['items'][0]['contentDetails']['relatedPlaylists']['uploads']

if __name__ == "__main__":
    playlist_id = get_playlist_id(CHANNEL_HANDLE, API_KEY)
    #print(f"Uploads playlist ID for channel '{CHANNEL_HANDLE}': {playlist_id}")