"""Download or join AHUT campus scenes. Python 3.8+, standard library only."""
import argparse
import concurrent.futures
import hashlib
from pathlib import Path
import shutil
import time
import urllib.request

BASE = 'https://github.com/ngudayaoshuo-beep/ahut-voxel-campus/releases/download/v1.0.0/'
MODELS = {
  "xiushan_voxel_v05.blend": {
    "sha256": "56529ae44647e3a5ab8951de93ec1e291ecd344f2e7f27b58ff838d9ae3104c8",
    "parts": {
      "xiushan_voxel_v05.blend.001": "2a09bb20f69a6930c847e4d8c2a32be52e50c2fd13c1c29a88f79e1e347b0994",
      "xiushan_voxel_v05.blend.002": "2bd3c852eeec14a15ac64c018e555540b777965c694cce3226486afa5006a9bf",
      "xiushan_voxel_v05.blend.003": "8bd7e3b40366e3bd612ceb45caa895def99fcdb2a02345bdaea719a9bb9465fc",
      "xiushan_voxel_v05.blend.004": "3d07f0996357b84990743b31f3c655f79e5ff0d93bb1e199013439086decef02",
      "xiushan_voxel_v05.blend.005": "5a8ec820801d344a465d481d01162d06f981c30203d1665cec24b3a8cc2feaf6",
      "xiushan_voxel_v05.blend.006": "6ec31fafc800332ca7e6b6aaf72b10c366ceb7ff8397364b78ab8937be581a34",
      "xiushan_voxel_v05.blend.007": "449da1659c83fc48fa57f5ea4d4a1bd2b64aa6b353015dfbda9a503235f9ae43",
      "xiushan_voxel_v05.blend.008": "ed3b32c8f46e2b61f366c78e8184a5c6e6acfa4daa173508156fd08fed2bb2cc",
      "xiushan_voxel_v05.blend.009": "0ecf1cfc11c1f338381552ca681f1d9be002e772f114840fd00ef2321bdfc235",
      "xiushan_voxel_v05.blend.010": "0b4c18c2032126c0171e9615989d9ac09f1de611244c55058a398110911b1e7d",
      "xiushan_voxel_v05.blend.011": "a1b72c2933566b6ffa2396a1c159d54bbf72c04d89b225ecd290ca4680ef6112",
      "xiushan_voxel_v05.blend.012": "6c7ad44971471c0fe15ac187926c63e4a2be43aefa488b728ac5e4f6a022a67e",
      "xiushan_voxel_v05.blend.013": "456bab14992e9f7f0222698c2f1878fc78400c9eabab91aa22eff78151ee1782",
      "xiushan_voxel_v05.blend.014": "26f93dd6394acc4503eac96c45d9db872cb4d4df788624810b9cc27acaa61193",
      "xiushan_voxel_v05.blend.015": "8818b9c9a11e0ada0252644e13e683bd0c6f1147857e36ae8587708b5e142b50",
      "xiushan_voxel_v05.blend.016": "9ab46670707f077c24794481882341e1317af3256ccae65c1e347189a416be27",
      "xiushan_voxel_v05.blend.017": "dc139dbf9e47811b9e752f1478b3de144fc916ff0debd3ad5acd7a0984678197",
      "xiushan_voxel_v05.blend.018": "f9aca7b29e241e7462414ac802ab849bc9dc60fd6df9cf2c2045017a84084559",
      "xiushan_voxel_v05.blend.019": "831ef0c963815a602e7327af68c7b603b22e18a150e5ce73420a39443b02eba6",
      "xiushan_voxel_v05.blend.020": "d9ad993f4ebdeca7e80ded9ad9b521d03970f73dde6060067d83641df0cdbb2f",
      "xiushan_voxel_v05.blend.021": "beea1432b1aba89e95bbf5b9363a1381243eb51fdfce30f64dc5586b33a0538f",
      "xiushan_voxel_v05.blend.022": "5b2c3354323b2fbadffd0e31b2acc52bd50782c8f4e59f8f894f7f4fdf6fdf77",
      "xiushan_voxel_v05.blend.023": "6ae72bbe49f19eeffb72547a23ffb34df4fa6c9ab16846d0b970d04016e89435",
      "xiushan_voxel_v05.blend.024": "d6d99d02330c9cc268a30fd4e6b90aa7bf93d909f32b223828e07442a2a6b893",
      "xiushan_voxel_v05.blend.025": "76bc8192867db553c4840ad041f5d3bc7edebb2fa84eb3204bb9df60edacd705",
      "xiushan_voxel_v05.blend.026": "68516bed98b9f4ce45921a915004339b0857f1f31829a11c6596dda37046df05",
      "xiushan_voxel_v05.blend.027": "30cd48c45440b0a8a6d4577db33a43da5f3d251942dd66e9a3de9d5373ce9a8a",
      "xiushan_voxel_v05.blend.028": "1a0f236f77971bc77e28ec593f43dace2999803ae45607bb894f518d392c9b10",
      "xiushan_voxel_v05.blend.029": "2958d963be6591519ecb3abdbcf836c9b71bc5c2c60a42b37640ee9de9493ffb",
      "xiushan_voxel_v05.blend.030": "8938535c624598a2f2c7c81c1af3c731f590fbda00150db9180855d2951d71a1",
      "xiushan_voxel_v05.blend.031": "ec0638ee2ff308b40bb48448b2bfbcd9e4b665aa2f8e7c54f4bd2077e8e24688",
      "xiushan_voxel_v05.blend.032": "94790e9041cf8feddd728425741bbcb94ae2a313917d3cb80fe027a4f054e0bd",
      "xiushan_voxel_v05.blend.033": "1d4a1895adbbb069e695542b875a2d3e2e92ddde195a729c37867053b0825a01",
      "xiushan_voxel_v05.blend.034": "47af3f981b2229b546ccb2888c6bfeb1e3d127baa2132e70111ec0a4d52acd0d",
      "xiushan_voxel_v05.blend.035": "9c02663d1c3236cf1a3427a8c14122ea50c11a017f3154e43c62d3317775f896",
      "xiushan_voxel_v05.blend.036": "fb2d831cd22a789cd445d3ca3a4ad8113e1bd226c4f5e1f6c862ad72074af861",
      "xiushan_voxel_v05.blend.037": "f5ddb1a124ddd0c4d6841f4588418f3089387e79a5c57dac289b25be60bcf655",
      "xiushan_voxel_v05.blend.038": "648574602c36fd874c692ff132d125b18457a84e1e1d367332079f4d35985240",
      "xiushan_voxel_v05.blend.039": "1aeb7b4df28d3336dd59c8cdbd2a1e811a4e1ab0a33a7f4777d831bc0202c7a1"
    }
  },
  "jiashan_voxel_v04.blend": {
    "sha256": "47f971025d969ece4fe2982309f6c209e2b60ea01ae63ead8de4d141a37c8fb9",
    "parts": {
      "jiashan_voxel_v04.blend.001": "67751895c4084e7cefa629267a5bdefb486e9262ac6f66ddd4ba3b234aa9cd86",
      "jiashan_voxel_v04.blend.002": "574d2fa1a000366129dcbbb78b4b89b1bc126a9061fd2eac4170904087fd1c34",
      "jiashan_voxel_v04.blend.003": "891cf42acf5374b075c83c0a1f972232fa6538792f6e5c4bb162f0a202483e07",
      "jiashan_voxel_v04.blend.004": "01e96e0e914a8a6fef2ed349409169b2bbc0bd8f7647b69998541a820b897267",
      "jiashan_voxel_v04.blend.005": "2d2597bfed853dc45c0760b5b6a84304bb9d3e312464802f82595807b7e26cef",
      "jiashan_voxel_v04.blend.006": "8f1c5b87bda8f2ff2ff7dfa38838c78578ee16a19cb0f247b576e118bdbad55d",
      "jiashan_voxel_v04.blend.007": "26866ab62055c9fd0041d9986c8bc795a3ec371b0c69722509774a0502c18eea",
      "jiashan_voxel_v04.blend.008": "0abd93978484a31132a4c4b105b2b4b22c599c622c32738cc8224557187dbe61",
      "jiashan_voxel_v04.blend.009": "a3dd2bee8e97a5c4eca826e43a3c13dc88a1d538c5f0e3e881e798aab6534968",
      "jiashan_voxel_v04.blend.010": "50d167850b8e0fe1afb2588f3b58930e6c451d924ce83443e4addf11d9005bfd",
      "jiashan_voxel_v04.blend.011": "8792dd0f61f0e2eb21b18596d7526ac38dc61834f29fe5861f31d9971d344a26",
      "jiashan_voxel_v04.blend.012": "e2ff11b728f720fa20fda95435320f1011c457d763d43d3f0ce1cb36616c702a",
      "jiashan_voxel_v04.blend.013": "471d09e558fe93bd9a9ce7c7a4941e2d8d4edb97bcee2ab6cc0a9b31f49c2173",
      "jiashan_voxel_v04.blend.014": "71dd1dea152a5b43ea90014698eeac7417ca41a8461f649b08934f13f14614de",
      "jiashan_voxel_v04.blend.015": "fa29dececf0b2760eee8d9ba9c5009be656be3c987899937b8c74a955757d976",
      "jiashan_voxel_v04.blend.016": "d401b7bfe4b6ea59c2e61906d79386574abbd2a8fe54f237554920b2e3a8238d",
      "jiashan_voxel_v04.blend.017": "9be1f6e61d792e4fb1e5fb4e1f48d128d62de09b16bd5e136cc52ce7afa7bfd6",
      "jiashan_voxel_v04.blend.018": "7838872a6901bc4d808a69865a35b9a0aed63e3cf43629c180be11e266a89637",
      "jiashan_voxel_v04.blend.019": "14a2bf1237687f3b2f1112a2544f9cf060ba4e3c5ed1acd887c283ea72cb5f41",
      "jiashan_voxel_v04.blend.020": "de7c3fa9f2f984720ab94e266eb1454dc86a274c85db6c758b8d49b3f22b194a",
      "jiashan_voxel_v04.blend.021": "d7819129703c3147905b19e27e3df327e508044d3cd8c99b5c8e1443b8f1c878",
      "jiashan_voxel_v04.blend.022": "dfd33d6e2bbdd10639ece69afc61080f4ce0eeb5894b3e4d131e9ce908f071e3",
      "jiashan_voxel_v04.blend.023": "6c3bab944d95c514f5d3aa0835c531551ce03e293b2d52fece67897404f06aad",
      "jiashan_voxel_v04.blend.024": "a3172e78d9db46c16786b70558b202662e1df4adab2c56e100d431d8c07b94ba",
      "jiashan_voxel_v04.blend.025": "77803e001ac1011ec63740997a00e0167d9dc61e034d4b35f535d0d1cea643ce",
      "jiashan_voxel_v04.blend.026": "1990eb413530181d9398b3e77087689b4627f66a36a5fd37140c459f284677e5",
      "jiashan_voxel_v04.blend.027": "041a38d6699e6e457802e038b73cd34a16071d5d30720521913042f3eca50477",
      "jiashan_voxel_v04.blend.028": "5888be00ab387f7e78e29586b78142c0a0789ee92b10e1b40474f4a6a3ca3fd7",
      "jiashan_voxel_v04.blend.029": "e85531aaa32fb1f5884e9c789a6f78fcd95318df02ac153b9b84c884de51734c",
      "jiashan_voxel_v04.blend.030": "5f05b30af1ff8afe90ea7c0f4051e746e985b6dd91f30cc144ea631f999f90d6",
      "jiashan_voxel_v04.blend.031": "be35d357544c702564fae7d535e8daa5314f69b0862d2347c80cb1216bda63af",
      "jiashan_voxel_v04.blend.032": "5c3b8759110f64cb8391a71353e7b54c5a57c04d4d67a0b2e912157e1cbc0a96",
      "jiashan_voxel_v04.blend.033": "b0efc988b084fd77b94d36e3de81214f57dbdc37897a9ad63c8c34c155254f0a",
      "jiashan_voxel_v04.blend.034": "8a220c860dba552e8933ac216ac4c3a7369d709fe229c10a4dc27cdde371daad",
      "jiashan_voxel_v04.blend.035": "c75f89361bb8458a186c372143fde17c47727ef500f58951a8710c75031ca1a6",
      "jiashan_voxel_v04.blend.036": "7435a97612eb918f7c9489e43e796fe1d8ae98f0dfbedf9aa739caa564c3fd7b",
      "jiashan_voxel_v04.blend.037": "d1abcc6c3136fef27a798de42663f4a6295f75e9005dc7da581b0373c5e3d4c8",
      "jiashan_voxel_v04.blend.038": "a2efd18555946f58798c714083c93f90a373a74d1ce80921aab0f8dce93d287d",
      "jiashan_voxel_v04.blend.039": "843d53f2765933d2611110a9b1440083a5f437426852f71fbc6606b0b7ca7db1",
      "jiashan_voxel_v04.blend.040": "75c8517bd6ef8f3dfc9d9cee5d2e17a6b16c014a9f76c58ff93d6422ce9a7091"
    }
  }
}



def digest(path):
    sha = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            sha.update(block)
    return sha.hexdigest()


def fetch(path, expected, offline):
    if path.exists():
        if digest(path) == expected:
            return path
        raise ValueError(f'已有分卷校验失败，请移走后重试 {path}')
    if offline:
        raise FileNotFoundError(path)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(BASE + path.name, timeout=120) as response:
                data = response.read(24 * 1024 * 1024 + 1)
            if hashlib.sha256(data).hexdigest() != expected:
                raise ValueError(f'下载校验失败 {path}')
            break
        except (OSError, ValueError):
            if attempt == 4:
                raise
            time.sleep(2 ** attempt)
    with path.open('xb') as output:
        output.write(data)
    return path


def join(filename, model, args):
    dst = args.output / filename
    if dst.exists():
        if digest(dst) != model['sha256']:
            raise FileExistsError(f'同名文件不同，已停止 {dst}')
        print('已验证', dst)
        return
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        futures = [pool.submit(fetch, args.parts / name, sha, args.offline)
                   for name, sha in model['parts'].items()]
        for i, future in enumerate(concurrent.futures.as_completed(futures), 1):
            print(f'{i}/{len(futures)}', future.result().name, flush=True)
    with dst.open('xb') as output:
        for future in futures:
            with future.result().open('rb') as src:
                shutil.copyfileobj(src, output)
    if digest(dst) != model['sha256']:
        raise ValueError(f'模型校验失败 {dst}')
    print('SHA-256 OK', dst)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('campus', choices=['xiushan', 'jiashan', 'all'])
    parser.add_argument('--offline', action='store_true', help='仅合并本地分卷')
    parser.add_argument('--parts', type=Path, default=Path('parts'))
    parser.add_argument('--output', type=Path, default=Path('.'))
    options = parser.parse_args()
    for folder in (options.parts, options.output):
        folder.mkdir(parents=True, exist_ok=True)
    for filename, model in MODELS.items():
        if options.campus == 'all' or filename.startswith(options.campus + '_'):
            join(filename, model, options)
