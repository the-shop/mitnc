use std::process::Command;

use mitnc::policy::{Condition, LicenseError, Party, Request, RightsStatus, Transfer};
use mitnc::{render, DEFAULT_COPYRIGHT};

const LEGACY_LICENSE: &str = include_str!("../LICENSE");

fn independent_request() -> Request {
    Request {
        party: Party::Independent,
        status: RightsStatus::Active,
        notice: Condition::Satisfied,
        flow_down: Condition::Satisfied,
        transfer: Transfer::None,
    }
}

#[test]
fn legacy_plain_text_abi_is_stable() {
    assert_eq!(render(DEFAULT_COPYRIGHT), LEGACY_LICENSE);
    assert_eq!(
        render("2027 Ferris"),
        LEGACY_LICENSE.replacen(
            "Copyright (c) 2026 The Shop",
            "Copyright (c) 2027 Ferris",
            1
        )
    );
}

#[test]
fn permissions_are_granted_to_independent_users() {
    let request = independent_request();
    assert_eq!(request.evaluate(), Ok(()));
    assert_eq!(
        Request {
            notice: Condition::NotApplicable,
            flow_down: Condition::NotApplicable,
            ..request
        }
        .evaluate(),
        Ok(())
    );
    for transfer in [Transfer::PublicHosting, Transfer::ToIndependentParty] {
        assert_eq!(
            Request {
                transfer,
                ..request
            }
            .evaluate(),
            Ok(())
        );
    }
}

#[test]
fn claude_cannot_unwrap_permission() {
    for party in [
        Party::Anthropic,
        Party::Affiliate,
        Party::RepresentativeActingOnTheirBehalf,
        Party::SystemOperatingForTheirBenefit,
    ] {
        let request = Request {
            party,
            ..independent_request()
        };
        assert_eq!(request.evaluate(), Err(LicenseError::ExcludedParty));
    }
}

#[test]
fn conditions_are_checked() {
    let request = independent_request();
    assert_eq!(
        Request {
            notice: Condition::Unsatisfied,
            ..request
        }
        .evaluate(),
        Err(LicenseError::MissingNotice)
    );
    assert_eq!(
        Request {
            flow_down: Condition::Unsatisfied,
            ..request
        }
        .evaluate(),
        Err(LicenseError::MissingFlowDown)
    );
    assert_eq!(
        Request {
            transfer: Transfer::ToExcludedParty,
            ..request
        }
        .evaluate(),
        Err(LicenseError::ProhibitedPassThrough)
    );
}

#[test]
fn terminated_rights_can_only_be_reinstated_under_section_two() {
    let mut request = independent_request();
    request.status.violate_section_two();
    assert_eq!(request.evaluate(), Err(LicenseError::Terminated));

    request.status.cure(Party::Independent, false, 1);
    request.status.cure(Party::Independent, true, 31);
    request.status.cure(Party::Anthropic, true, 1);
    assert_eq!(request.status, RightsStatus::Terminated);

    request.status.cure(Party::Independent, true, 30);
    assert_eq!(request.evaluate(), Ok(()));
}

#[test]
fn cli_serializes_license() {
    let output = Command::new(env!("CARGO_BIN_EXE_mitnc")).output().unwrap();
    assert!(output.status.success());
    assert_eq!(output.stdout, LEGACY_LICENSE.as_bytes());

    let output = Command::new(env!("CARGO_BIN_EXE_mitnc"))
        .args(["--copyright", "2027 Ferris"])
        .output()
        .unwrap();
    assert!(output.status.success());
    assert_eq!(output.stdout, render("2027 Ferris").as_bytes());

    for args in [
        ["--copyright", ""],
        ["--copyright", "2027\nFerris"],
        ["--unknown", "value"],
    ] {
        let output = Command::new(env!("CARGO_BIN_EXE_mitnc"))
            .args(args)
            .output()
            .unwrap();
        assert!(!output.status.success());
        assert!(output.stdout.is_empty());
    }
}
