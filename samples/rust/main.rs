use std::collections::HashMap;
use std::fmt;

/// A simple bank ledger to show off traits, enums and lifetimes.
#[derive(Debug, Clone, PartialEq)]
enum Transaction {
    Deposit(u64),
    Withdraw(u64),
    Transfer { to: String, amount: u64 },
}

#[derive(Debug)]
enum LedgerError {
    Insufficient { needed: u64, available: u64 },
    UnknownAccount(String),
}

impl fmt::Display for LedgerError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            LedgerError::Insufficient { needed, available } => {
                write!(f, "need {needed}, only have {available}")
            }
            LedgerError::UnknownAccount(name) => write!(f, "no account named {name}"),
        }
    }
}

struct Ledger<'a> {
    owner: &'a str,
    balances: HashMap<String, u64>,
}

impl<'a> Ledger<'a> {
    const STARTING_BALANCE: u64 = 100;

    fn new(owner: &'a str) -> Self {
        let mut balances = HashMap::new();
        balances.insert(owner.to_string(), Self::STARTING_BALANCE);
        Ledger { owner, balances }
    }

    fn apply(&mut self, tx: &Transaction) -> Result<u64, LedgerError> {
        let balance = self.balances.get_mut(self.owner).ok_or_else(|| {
            LedgerError::UnknownAccount(self.owner.to_string())
        })?;

        match tx {
            Transaction::Deposit(amount) => *balance += amount,
            Transaction::Withdraw(amount) | Transaction::Transfer { amount, .. } => {
                if *amount > *balance {
                    return Err(LedgerError::Insufficient { needed: *amount, available: *balance });
                }
                *balance -= amount;
            }
        }
        Ok(*balance)
    }
}

fn main() {
    let mut ledger = Ledger::new("alice");
    let history = vec![
        Transaction::Deposit(50),
        Transaction::Withdraw(30),
        Transaction::Transfer { to: "bob".into(), amount: 500 },
    ];

    for tx in &history {
        match ledger.apply(tx) {
            Ok(balance) => println!("{tx:?} -> balance {balance}"),
            Err(e) => eprintln!("{tx:?} failed: {e}"),
        }
    }
}
