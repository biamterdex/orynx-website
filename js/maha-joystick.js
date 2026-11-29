/* Homepage only: interactive joystick on the Maha Bot teleoperation mock-up (needs nipplejs). */
(function () {
  'use strict';
  var joyContainer = document.querySelector('.joy-outer');
  if (!joyContainer || typeof nipplejs === 'undefined') return;

  joyContainer.innerHTML = '';

  var joystick = nipplejs.create({
    zone: joyContainer,
    mode: 'static',
    position: { left: '50%', top: '50%' },
    color: '#B84A22',
    size: 60
  });

  var cmdCode = document.querySelector('.hud-bottom-bar code');

  joystick.on('move', function (evt, data) {
    if (data && data.vector && cmdCode) {
      var linearX = data.vector.y.toFixed(2);
      var angularZ = (-data.vector.x).toFixed(2);
      cmdCode.textContent = 'TOPIC: /cmd_vel [linear.x: ' + linearX + 'm/s, angular.z: ' + angularZ + 'rad/s]';
    }
  });

  joystick.on('end', function () {
    if (cmdCode) cmdCode.textContent = 'TOPIC: /cmd_vel [linear.x: 0.0m/s, angular.z: 0.0rad/s]';
  });
})();
