//! The license's branching logic, with exhaustive matching.
//!
//! Callers supply the facts needed to apply Sections 1 and 2. The full
//! text, including the disclaimer and severability clause, is in `render`.

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Party {
    Independent,
    /// Anthropic, PBC, including its successors and assigns.
    Anthropic,
    /// An affiliate as defined in Section 2(a)(i).
    Affiliate,
    /// An officer, employee, contractor, or other representative acting for them.
    RepresentativeActingOnTheirBehalf,
    /// A system owned, operated, or controlled by them and operating for their benefit.
    SystemOperatingForTheirBenefit,
}

impl Party {
    pub fn is_excluded(self) -> bool {
        match self {
            Self::Independent => false,
            Self::Anthropic
            | Self::Affiliate
            | Self::RepresentativeActingOnTheirBehalf
            | Self::SystemOperatingForTheirBenefit => true,
        }
    }
}

/// Whether an applicable license condition has been met.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Condition {
    NotApplicable,
    Satisfied,
    Unsatisfied,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Transfer {
    None,
    PublicHosting,
    ToIndependentParty,
    /// Sublicensing, transferring, selling, or knowingly providing the Work.
    ToExcludedParty,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum RightsStatus {
    Active,
    Terminated,
}

impl RightsStatus {
    /// Section 2(d): violations of Section 2 terminate the breaching party's rights.
    pub fn violate_section_two(&mut self) {
        *self = Self::Terminated;
    }

    /// Section 2(d): an independent licensee may cure an unintentional breach.
    pub fn cure(&mut self, party: Party, unintentional: bool, days_since_written_notice: u32) {
        if !party.is_excluded() && unintentional && days_since_written_notice <= 30 {
            *self = Self::Active;
        }
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum LicenseError {
    ExcludedParty,
    Terminated,
    MissingNotice,
    MissingFlowDown,
    ProhibitedPassThrough,
}

/// The facts relevant to the permission grant and Sections 1 and 2.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Request {
    pub party: Party,
    pub status: RightsStatus,
    pub notice: Condition,
    pub flow_down: Condition,
    pub transfer: Transfer,
}

impl Request {
    /// Permission is hereby granted, subject to `Result`.
    pub fn evaluate(self) -> Result<(), LicenseError> {
        if self.party.is_excluded() {
            return Err(LicenseError::ExcludedParty);
        }
        if self.status == RightsStatus::Terminated {
            return Err(LicenseError::Terminated);
        }
        if self.notice == Condition::Unsatisfied {
            return Err(LicenseError::MissingNotice);
        }
        if self.flow_down == Condition::Unsatisfied {
            return Err(LicenseError::MissingFlowDown);
        }
        if self.transfer == Transfer::ToExcludedParty {
            return Err(LicenseError::ProhibitedPassThrough);
        }
        Ok(())
    }
}
