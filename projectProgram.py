import pandas as panda
import hashlib

#importing the dataset
#ps make sure dataset is in same directory as program
data = panda.read_csv("incidents.csv")

#filtering for healthcare
healthIncidents = data[data["sector"] == "Healthcare"]

#filtering for date
healthIncidents["incident-date"] = panda.to_datetime(healthIncidents["incident-date"],format="mixed",dayfirst=True)
healthIncidents = healthIncidents[(healthIncidents["incident-date"].dt.year >= 2020) & (healthIncidents["incident-date"].dt.year <= 2023)]

#excluding victims that do not fit the given parameters
excludedVictims = ["Dr Reddy's Laboratories", "Varian Medical Systems", "TransForm Shared Service Organization", "Hawaii Medical Service Association"]

'''
reason for each excluded victim

Dr Reddy's Laboratories is a pharmacutical company
Varian Medical Systems is a medical technology company
TransForm Shared Service Organization is an IT company that specializes in medical spaces
Hawaii Medical Service Association is an insurance company
'''

healthIncidents = healthIncidents[~healthIncidents["victim"].isin(excludedVictims)]

#sha256 hashing of incidents
def getHash(x):
    return hashlib.sha256(x.encode()).hexdigest()
healthIncidents["sha256"] = healthIncidents["uuid"].apply(getHash)

#picking the first 6 of each year
def sortHash(group):
    return group.sort_values("sha256")
healthIncidents = healthIncidents.groupby(healthIncidents["incident-date"].dt.year,group_keys=False).apply(sortHash)
selectedHealthIncidents = healthIncidents.groupby(healthIncidents["incident-date"].dt.year).head(6)

#sending the selected incidents to another .csv file
selectedHealthIncidents.to_csv("selectedHealthIncidents.csv", index=False)

#temp print chekcing
#print(selectedHealthIncidents["incident-date"].dt.year.value_counts().sort_index())
print(selectedHealthIncidents)
