import requests

# Maybe use urllib.request instead of requests??

class Download:

  def __init__(self, user_name="MILKAA-55", repo_name="trash-autonomous"):
    self.user_name = user_name
    self.repo_name = repo_name
    self.url = f"https://github.com/{self.user_name}/{self.repo_name}"

    
    self.message = ""
    self.success = False

    
    self.check_repo()

  def check_repo(self):
    try:
      print(f"Check at {self.url}...")
      # self.message = f"Check at {self.url}..."
      responses = requests.get(self.url, timeout=10)
      responses.raise_for_status()

      
      self.success = True
      self.message = f"Repository accessible! (Code HTTP: {responses.status_code})"
      print(self.message)

    except requests.exceptions.Timeout:
      self.success = False
      self.message = "Timeout expired..."
      print(self.message)

    except requests.exceptions.HTTPError as err:
      self.success = False
      self.message = f"❌ Error HTTP: {err}"
      print(self.message)

    except requests.exceptions.RequestException as err:
      self.success = False
      self.message = f"Unexpected network error: {err}"
      print(self.message)


def download_it(self):
  print("Gonna download the folder 'firmware'.")

if __name__ == "__main__":
  downloader = Download()
  print("Message récupéré :", downloader.message)