"""Exceptions personnalisees du systeme de gestion de clinique."""


class AgeInvalideError(Exception):
    """Exception levee lorsqu'un age est invalide."""


class NomInvalideError(Exception):
    """Exception levee lorsqu'un nom est invalide."""


class RendezVousError(Exception):
    """Exception levee lorsqu'un rendez-vous est invalide."""

