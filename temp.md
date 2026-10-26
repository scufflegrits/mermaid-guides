Console output: 

```console
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> PUPPETEER_SKIP_DOWNLOAD=true npm install --save-dev @mermaid-js/mermaid-cli puppeteer
bash: npm: command not found
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.8/install.sh -o /tmp/nvm-install.sh
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> bash /tmp/nvm-install.sh
=> Downloading nvm from git to '/home/sysadmin/.nvm'
=> Cloning into '/home/sysadmin/.nvm'...
remote: Enumerating objects: 520, done.
remote: Counting objects: 100% (520/520), done.
remote: Compressing objects: 100% (444/444), done.
remote: Total 520 (delta 68), reused 286 (delta 50), pack-reused 0 (from 0)
Receiving objects: 100% (520/520), 545.71 KiB | 7.09 MiB/s, done.
Resolving deltas: 100% (68/68), done.
* (HEAD detached at FETCH_HEAD)
  master
=> Compressing and cleaning up git repository

=> Appending nvm source string to /home/sysadmin/.bashrc
=> Appending bash_completion source string to /home/sysadmin/.bashrc
=> Close and reopen your terminal to start using nvm or run the following to use it now:

export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"  # This loads nvm
[ -s "$NVM_DIR/bash_completion" ] && \. "$NVM_DIR/bash_completion"  # This loads nvm bash_completion
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> vi ~/.bashrc
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> source .bashrc
bash: .bashrc: No such file or directory
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> source ~/.bashrc
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> nvm

Node Version Manager (v0.40.8)

Note: <version> refers to any version-like string nvm understands. This includes:
  - full or partial version numbers, starting with an optional "v" (0.10, v0.1.2, v1)
  - default (built-in) aliases: node, stable, unstable, iojs, system
  - custom aliases you define with `nvm alias foo`

 Any options that produce colorized output should respect the `--no-colors` option.

Usage:
  nvm --help                                  Show this message
    --no-colors                               Suppress colored output
  nvm --version                               Print out the installed version of nvm
  nvm install [<version>]                     Download and install a <version>. Uses .nvmrc if version is omitted; otherwise errors.
   The following optional arguments, if provided, must appear directly after `nvm install`:
    -s                                        Skip binary download, install from source only.
    -b                                        Skip source download, install from binary only.
                                              (set NVM_NO_SOURCE_FALLBACK=1 to make this the default for every install)
    --reinstall-packages-from=<version>       When installing, reinstall packages installed in <node|iojs|node version number>
    --lts                                     When installing, only select from LTS (long-term support) versions
    --lts=<LTS name>                          When installing, only select from versions for a specific LTS line
    --skip-default-packages                   When installing, skip the default-packages file if it exists
    --latest-npm                              After installing, attempt to upgrade to the latest working npm on the given node version
    --no-progress                             Disable the progress bar on any downloads
    --offline                                 Install from cache only, without downloading anything
    --alias=<name>                            After installing, set the alias specified to the version specified. (same as: nvm alias <name> <version>)
    --default                                 After installing, set default alias to the version specified. (same as: nvm alias default <version>)
    --save                                    After installing, write the specified version to .nvmrc
  nvm uninstall <version>                     Uninstall a version
  nvm uninstall --lts                         Uninstall using automatic LTS (long-term support) alias `lts/*`, if available.
  nvm uninstall --lts=<LTS name>              Uninstall using automatic alias for provided LTS line, if available.
  nvm use [current | <version>]               Modify PATH to use <version>. Uses .nvmrc if version is omitted; otherwise errors.
   The following optional arguments, if provided, must appear directly after `nvm use`:
    --silent                                  Silences stdout/stderr output
    --lts                                     Uses automatic LTS (long-term support) alias `lts/*`, if available.
    --lts=<LTS name>                          Uses automatic alias for provided LTS line, if available.
    --save                                    Writes the specified version to .nvmrc.
  nvm exec [current | <version>] [<command>]  Run <command> on <version>. Uses .nvmrc if version is omitted; otherwise errors.
   The following optional arguments, if provided, must appear directly after `nvm exec`:
    --silent                                  Silences stdout/stderr output
    --lts                                     Uses automatic LTS (long-term support) alias `lts/*`, if available.
    --lts=<LTS name>                          Uses automatic alias for provided LTS line, if available.
  nvm run [current | <version>] [<args>]      Run `node` on <version> with <args> as arguments. Uses .nvmrc if version is omitted; otherwise errors.
   The following optional arguments, if provided, must appear directly after `nvm run`:
    --silent                                  Silences stdout/stderr output
    --lts                                     Uses automatic LTS (long-term support) alias `lts/*`, if available.
    --lts=<LTS name>                          Uses automatic alias for provided LTS line, if available.
  nvm current                                 Display the active node version (resolved via $PATH; not affected by .nvmrc).
  nvm ls [<version>]                          List installed versions, matching a given <version> if provided
    --no-colors                               Suppress colored output
    --no-alias                                Suppress `nvm alias` output
  nvm ls-remote [<version>]                   List remote versions available for install, matching a given <version> if provided
    --lts                                     When listing, only show LTS (long-term support) versions
    --lts=<LTS name>                          When listing, only show versions for a specific LTS line
    --no-colors                               Suppress colored output
  nvm version <version>                       Resolve the given description to a single local version
  nvm version-remote <version>                Resolve the given description to a single remote version
    --lts                                     When listing, only select from LTS (long-term support) versions
    --lts=<LTS name>                          When listing, only select from versions for a specific LTS line
  nvm deactivate                              Undo effects of `nvm` on current shell
    --silent                                  Silences stdout/stderr output
  nvm alias [<pattern>]                       Show all aliases beginning with <pattern>
    --no-colors                               Suppress colored output
  nvm alias <name> <version>                  Set an alias named <name> pointing to <version>
  nvm unalias <name>                          Deletes the alias named <name>
  nvm install-latest-npm                      Attempt to upgrade to the latest working `npm` on the current node version
  nvm reinstall-packages <version>            Reinstall global `npm` packages contained in <version> to current version
  nvm unload                                  Unload `nvm` from shell
  nvm which [current | <version>]             Display path to installed node version. Uses .nvmrc if version is omitted; otherwise errors.
    --silent                                  Silences stdout/stderr output when a version is omitted
  nvm cache dir                               Display path to the cache directory for nvm
  nvm cache clear                             Empty cache directory for nvm
  nvm set-colors [<color codes>]              Set five text colors using format "yMeBg". Available when supported.
                                               Initial colors are:
                                                  bygre
                                               Color codes:
                                                r/R = red / bold red
                                                g/G = green / bold green
                                                b/B = blue / bold blue
                                                c/C = cyan / bold cyan
                                                m/M = magenta / bold magenta
                                                y/Y = yellow / bold yellow
                                                k/K = black / bold black
                                                e/W = light grey / white
Example:
  nvm install 8.0.0                     Install a specific version number
  nvm use 8.0                           Use the latest available 8.0.x release
  nvm run 6.10.3 app.js                 Run app.js using node 6.10.3
  nvm exec 4.8.3 node app.js            Run `node app.js` with the PATH pointing to node 4.8.3
  nvm alias default 8.1.0               Set default node version on a shell
  nvm alias default node                Always default to the latest available node version on a shell

  nvm install node                      Install the latest available version
  nvm use node                          Use the latest version
  nvm install --lts                     Install the latest LTS version
  nvm use --lts                         Use the latest LTS version

  nvm set-colors cgYmW                  Set text colors to cyan, green, bold yellow, magenta, and white

Note:
  to remove, delete, or uninstall nvm - just remove the `$NVM_DIR` folder (usually `~/.nvm`)

┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> PUPPETEER_SKIP_DOWNLOAD=true npm install --save-dev @mermaid-js/mermaid-cli puppeteer
bash: npm: command not found
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> nvm install 24
Downloading and installing node v24.22.1...
Downloading https://nodejs.org/dist/v24.22.1/node-v24.22.1-linux-x64.tar.xz...
######################################################################################################################################################################################## 100.0%
Computing checksum with sha256sum
Checksums matched!
Now using node v24.22.1 (npm v11.19.1)
Creating default alias: default -> 24 (-> v24.22.1 *)
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> nvm alias default 24
default -> 24 (-> v24.22.1)
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> node --version
v24.22.1
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> npm --version
11.19.1
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> cd ~/projects/zta-decomposition
total 164K
drwxrwxr-x 3 sysadmin sysadmin 4.0K 2026-10-24 23:28 architecture/
drwxrwxr-x 6 sysadmin sysadmin 4.0K 2026-10-24 23:25 controls/
drwxrwxr-x 2 sysadmin sysadmin 4.0K 2026-10-24 23:28 pillars/
drwxrwxr-x 2 sysadmin sysadmin 4.0K 2026-10-24 23:28 procurement/
drwxrwxr-x 2 sysadmin sysadmin 4.0K 2026-10-24 23:28 references/
drwxrwxr-x 2 sysadmin sysadmin 4.0K 2026-10-24 23:40 standards/
drwxrwxr-x 3 sysadmin sysadmin 4.0K 2026-10-24 23:31 tests/
drwxrwxr-x 3 sysadmin sysadmin 4.0K 2026-10-24 23:32 tools/
-rw-rw-r-- 1 sysadmin sysadmin   39 2026-10-24 23:28 .gitignore
-rw-rw-r-- 1 sysadmin sysadmin  314 2026-10-24 23:32 audit-config.json
-rw-rw-r-- 1 sysadmin sysadmin  429 2026-10-24 23:42 audit-report.md
-rw-rw-r-- 1 sysadmin sysadmin  55K 2026-10-24 23:22 mermaid-best-practices-r1.0.5.md
-rw-rw-r-- 1 sysadmin sysadmin 4.7K 2026-10-24 23:32 README.md
-rw-rw-r-- 1 sysadmin sysadmin  40K 2026-10-24 23:22 zta-decomposition-handoff.md
-rw-rw-r-- 1 sysadmin sysadmin  14K 2026-10-24 23:41 zta-project-guide.md
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> PUPPETEER_SKIP_DOWNLOAD=true npm install --save-dev @mermaid-js/mermaid-cli puppeteer

added 195 packages in 12s

25 packages are looking for funding
  run `npm fund` for details
npm warn install-scripts 1 package has install scripts not yet covered by allowScripts:
npm warn install-scripts   puppeteer@25.16.0 (postinstall: node install.mjs)
npm warn install-scripts
npm warn install-scripts Run `npm install-scripts ls` to review, or `npm install-scripts approve <pkg>` to allow.
npm notice
npm notice New major version of npm available! 11.19.1 -> 12.2.1
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.1
npm notice To update run: npm install -g npm@12.2.1
npm notice
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> npm install -g npm@12.2.1

removed 8 packages, and changed 77 packages in 2s

15 packages are looking for funding
  run `npm fund` for details
┌── ~/projects/zta-decomposition @ devdeb (sysadmin)
└─> PUPPETEER_SKIP_DOWNLOAD=true npm install --save-dev @mermaid-js/mermaid-cli puppeteer

up to date, audited 196 packages in 724ms

25 packages are looking for funding
  run `npm fund` for details

2 low severity vulnerabilities

To address all issues (including breaking changes), run:
  npm audit fix --force

Run `npm audit` for details.
npm warn install-scripts 1 package had install scripts blocked because they are not covered by allowScripts:
npm warn install-scripts   puppeteer@25.16.0 (postinstall: node install.mjs)
npm warn install-scripts
npm warn install-scripts Run `npm install-scripts ls` to review, or `npm install-scripts approve <pkg>` to allow.
```
