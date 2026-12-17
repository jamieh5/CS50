API = "https://api.jolpi.ca/ergast/f1/current/next.json";

async function getData() {
  try {
    const response = await fetch(API);
    if (!response.ok) {
      throw new Error(`Response status: ${response.status}`);
    }

    const result = await response.json();
    const data = result.MRData.RaceTable.Races[0].raceName;
    return data;
  } catch (error) {
    console.error(error.message);
  }
}

async function updateText() {
  nextRace = await getData();
  if (nextRace == undefined) {
    nextRace = "Season Break";
  }
  document.querySelector(".next-race").textContent = `Next Race: ${nextRace}`;
}

updateText();
