
CREATE TABLE ErrorLog (
    ErrorId INT PRIMARY KEY,
    CustomerId VARCHAR(100),
    ErrorReason VARCHAR(500),
    RawRow VARCHAR(1000),
    LoggedAt TIMESTAMP
);