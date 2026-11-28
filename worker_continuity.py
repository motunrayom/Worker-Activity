#import pandas for data transformation and storage
import pandas as pd

#Assuming the is in the directory where the program is run 
try:
    
    dataset = pd.read_csv("worker_activity.csv")
    
#Otherwise provide the right directory to the dataset    
except FileNotFoundError:
    try:
        
        data_directory = input("Enter dataset directory->>")
        dataset = pd.read_csv(data_directory)
        
    except FileNotFoundError:
    
        print("The file directory is not correct. So this algorithm will not run. \nRemember to append .csv to the end of the directory and do no enclose with a quotation mark.")
        raise SystemExit(1) 
def work_continuity(dataset):
    
    """
    This function obtain the continuity of work for each user.
    
    Input: Pandas DataFrame object
    Output: Pandas DataFrame object with Worker and continuity as columns
    """
        
    # check if the input is a DataFrame
    if isinstance(dataset,pd.DataFrame):
        try:
            #For consistency, we will sort the dataset by Worker and assign it to a new Object
            dataset["Date"] = pd.to_datetime(dataset["Date"], format="%d/%m/%Y %H:%M")
            new_data = dataset.sort_values(by=["Worker", "Date"]).reset_index(drop=True)
            
        except KeyError:
        
            return "Your dataset does not have Worker column. So this algorithm will not run"
        else:
            #Let's declare a counter container as a an empty dictionary 
            continuity = {}
            current = 0
            
            #Then, we loop through the dataset rows and check for the conditions
            for x in range(len(new_data)):
                
                worker = new_data.loc[x, "Worker"]
                
                if x == 0 or worker != new_data.loc[x-1, "Worker"]:
                    current = 1
                else:
                
                    # Check if a worker is active
                    is_active = (new_data.loc[x, "Date"] - new_data.loc[x-1, "Date"]).days <= 6

                    # Check if a worker did not switch to a different employer
                    isnot_change_employer = new_data.loc[x, 'Employer'] == new_data.loc[(x-1), 'Employer']
                    
                    # Check if a worker did not switch to a different role
                    isnot_change_role = new_data.loc[x, 'Role'] == new_data.loc[(x-1), 'Role']
                
                    # Check if a worker is active and did not switch employer and role
                    if isnot_change_employer and isnot_change_role and is_active:
                        current += 1
                    else:
                        current = 1
                continuity[worker] = max(continuity.get(worker, 0), current)      
            #save the result into a DataFrame object
            final_data = pd.DataFrame(zip(continuity.keys(),continuity.values()),columns=["Worker","Continuity"])
            
            #sort the Dataframe with respect to Continuity (In descending order)
            final_data = final_data.sort_values(by="Continuity",ascending = False)

            #save the data as "results.csv"
            final_data.to_csv("results.csv",index=False)
            return final_data
    else:
        return f"The algorithm expect a DataFrame object, however a {type(dataset)} object was passed"
            
# run if imported directly
if __name__ =="__main__":
    work_continuity(dataset)
