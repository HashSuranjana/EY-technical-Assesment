class Ticket :
    ticketID = 1001
    employeeID = 501
    category = "Network"
    priority = "High"
    description = "Urgent: unable to connect to the office VPN"
    createdAt = "2026-11-30T08:30:00Z"
    slaDeadline = ""
    riskProbability = 1
    status = 0

    def __init__(self, ticketID,employeeID,category,priority,description,createdAt,slaDeadline,riskProbability,status):
        self.ticketID = ticketID
        self.employeeID = employeeID
        self.category = category
        self.priority = priority
        self.description = description
        self.createdAt = createdAt
        self.slaDeadline = slaDeadline
        self.riskProbability = riskProbability
        self.status = status


        if self.description == "":
            print("Description Cannot be null")

    def calculateSlaDeadline:



    def isHighRisk:


