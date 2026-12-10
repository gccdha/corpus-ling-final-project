{
  description = "A basic flake providing a devShell";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs?ref=nixos-unstable";
  };

  outputs = { nixpkgs, ... }: {
    devShells = builtins.mapAttrs (system: pkgs: {
      default = pkgs.mkShell {
        packages = with pkgs; [
          python3
          python3.pkgs.nltk
          python3.pkgs.spacy
          python3.pkgs.spacy
          python3.pkgs.spacy-models.en_core_web_lg
          python3.pkgs.pandas
          python3.pkgs.matplotlib
          python3.pkgs.jupyter
          python3.pkgs.statsmodels
        ];
        
        #uncomment this and fill with your shell hook
        shellHook = ''
          export SHELL=zsh
          exec zsh
        '';
      };
    }) nixpkgs.legacyPackages;
  };
}
