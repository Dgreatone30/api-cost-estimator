#Step 1: Asking the user for the c;lient/environment name and clean up itsformatting.
# .title() capitalizes the first letter of each word
client_name=input("Enter client or project name: ").title()

# Step 2: Asking for a short tag list seperated by spaces (For eg: "api sync prod").
# .split() turns a single string into a list of seperate words/pieces
raw_tags=input("Enter environment tags seperated by spaces: ")

#Step 3: Asking for numeric values needed for batch and quota math
# int() converts text from input() into a whole number so we can do math with it
total_records=int(input("Enter total records to sync: "))
batch_size=int(input("Enter records per batch:"))
daily_limit=int(input("Enter daily record limit: "))

#Step 4: Perform core math operations (+,-,*,/,%)
# / gives exact divisions; //is floor/whole batches; %gives leftover recordsafter full batches.
full_batches=total_records//batch_size
leftover_records=total_records%batch_size
remaining_quota=daily_limit-total_records
double_volume=total_records*2
combined_count=total_records+batch_size

#Step 5: Print a clean report using f-strings (print(f"...")) to embed variables and results
print("\n---Deployment Batch & Quota Summary ---")
print(f"Client: {client_name}")
print(f"Tags: {raw_tags}")
print(f"Full Batches of {batch_size}: {full_batches}")
print(f"Leftover records (remainder via %): {leftover_records}")
print(f"Remaining daily quota (via-): {remaining_quota}")
print(f"Combined records +Batch size(via +): {combined_count}")
print(f"Projected 2x volume (via *): {double_volume}")
print(f"Exact records per batch ratio (via /): {total_records/batch_size}")

#Run
